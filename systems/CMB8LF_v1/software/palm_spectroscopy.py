# ============================================================
# CMB8LF v1 — palm_spectroscopy.py
# Tactile Spectroscopy in the Laser Palm
# Layer 2: SWIR MEMS-FPI (Hamamatsu C15713 or trinamiX)
# Layer 3: Micro-LIBS (Hamamatsu C12880MA)
#
# Platform: Palm RP2350 (MicroPython)
# CAN output: only compressed mineral array
# NEVER raw spectral data over CAN bus
#
# Proprietary · All rights reserved · Chrystal Moon Base · 2026
# ============================================================
# LIBS TECHNICAL NOTE:
#   Micro-LIBS requires high peak powers (>100 kW, ns pulses)
#   The existing 808nm 2W CW diode laser is not directly suitable
#   Adaptation: short pulse drivers (IXYS IXDD614 or equivalent)
#   can generate microsecond pulses of ~50-500 mA burst
#   Alternative: dedicated LIBS laser module (separate component)
#   In vacuum the plasma threshold is lower → higher chance of success
#   Status: experimental — validation required in phase 2
# ============================================================

import time
from machine import Pin, SPI, I2C, ADC

# ── HARDWARE PINS (Palm RP2350) ───────────────────────────────
SPI_SCK   = 10   # SPI clock
SPI_MOSI  = 11   # SPI data to sensor
SPI_MISO  = 12   # SPI data from sensor
SPI_CS_SWIR  = 13  # Chip select SWIR (C15713)
SPI_CS_LIBS  = 14  # Chip select LIBS (C12880MA)
I2C_SDA   = 4    # I2C data
I2C_SCL   = 5    # I2C clock
LIBS_TRIGGER = 6 # GPIO trigger for LIBS measurement
LIBS_PULSE   = 7 # Puls driver trigger (laser Q-switch)

spi = SPI(1, baudrate=5_000_000,
          sck=Pin(SPI_SCK),
          mosi=Pin(SPI_MOSI),
          miso=Pin(SPI_MISO))
i2c = I2C(0, sda=Pin(I2C_SDA), scl=Pin(I2C_SCL), freq=400_000)

libs_trigger = Pin(LIBS_TRIGGER, Pin.OUT, value=0)
libs_pulse   = Pin(LIBS_PULSE,   Pin.OUT, value=0)
swir_cs      = Pin(SPI_CS_SWIR,  Pin.OUT, value=1)
libs_cs      = Pin(SPI_CS_LIBS,  Pin.OUT, value=1)

# Reference emission wavelengths for LIBS (nm)
LIBS_EMISSION_LINES = {
    "Si":  [212.4, 251.6, 288.2],  # Silicon
    "Al":  [308.2, 309.3, 394.4],  # Aluminium
    "Ca":  [393.4, 396.8, 422.7],  # Calcium
    "Fe":  [374.5, 438.4, 526.9],  # Iron
    "Mg":  [279.6, 280.3, 285.2],  # Magnesium
    "Ti":  [334.2, 336.1, 337.3],  # Titanium
}

# SWIR absorption bands for material identification (nm)
SWIR_ABSORPTION_BANDS = {
    "H2O_ice":     [1490, 1520, 1820],   # Water-ice absorption
    "OH_hydroxyl": [1380, 1410],          # OH groups in minerals
    "feldspar":    [1550, 1750],          # Feldspar texture
    "pyroxene":    [1650, 1900],          # Pyroxeen
}

# ── SWIR MEMS-FPI SPECTROMETER ────────────────────────────────
class SWIRSpectrometer:
    """
    Hamamatsu C15713 MEMS Fabry-Perot Interferometer
    Range: 1150-2150nm (adjustable via FPI voltage)
    Interface: SPI + I2C control

    Use: pre-sinter check
    - Detects the presence of H2O ice
    - Identifies feldspar texture
    - Determines the moisture content of regolith
    Mass: ~20 grams
    """

    C15713_ADDR = 0x18  # I2C for control registers

    def __init__(self):
        self._calibrated = False
        self._scan_range = (1500, 1850)  # nm — relevant range

    def begin_scan(self, start_nm: int = 1500,
                   end_nm: int = 1850) -> bool:
        """Start a spectral scan over the given wavelength range."""
        try:
            # Set FPI voltage via I2C
            ctrl_byte = int((start_nm - 1150) / 1000 * 255)
            i2c.writeto_mem(self.C15713_ADDR, 0x01,
                            bytes([ctrl_byte]))
            time.sleep_ms(50)  # FPI stabilisation
            return True
        except OSError:
            print("[SWIR] Sensor not reachable")
            return False

    def read_spectrum(self) -> list:
        """
        Read out spectrum as list of intensity values.
        Each value corresponds to one FPI step (~5nm/step).
        Return: list of 70 floats (1500-1850nm @ 5nm step)
        """
        spectrum = []
        try:
            swir_cs.value(0)
            n_steps = 70
            for step in range(n_steps):
                # Set wavelength
                lam = self.SWIR_ABSORPTION_BANDS  # only used as ref
                ctrl = int(step * 255 / n_steps)
                i2c.writeto_mem(self.C15713_ADDR, 0x01, bytes([ctrl]))
                time.sleep_ms(5)
                # Read ADC value
                raw = spi.read(2)
                val = (raw[0] << 8 | raw[1]) / 65535.0
                spectrum.append(val)
            swir_cs.value(1)
        except Exception as e:
            print(f"[SWIR] Leesfout: {e}")
            spectrum = [0.5] * 70  # fallback
        return spectrum

    def analyse(self) -> dict:
        """
        Full SWIR analysis pipeline.
        Return: compressed material info for CAN bus.
        Raw spectrum stays local on RP2350.
        """
        if not self.begin_scan():
            return {}

        spectrum = self.read_spectrum()

        # Detect H2O ice via absorption depth
        # Ice absorption at ~1490nm en ~1820nm
        low_idx  = 0    # ~1500nm
        ice_idx1 = -2   # ~1820nm
        baseline = spectrum[35]  # ~1675nm (no absorption expected)

        ice_depth = baseline - spectrum[ice_idx1]
        ice_detected = ice_depth > 0.08  # threshold after calibration

        # Feldspar check via absorption at ~1550nm
        feldspar_idx = 10  # ~1550nm
        feldspar_depth = baseline - spectrum[feldspar_idx]
        feldspar_detected = feldspar_depth > 0.05

        # OH check ~1410nm
        oh_idx = 2  # ~1510nm (approximation)
        oh_present = baseline - spectrum[oh_idx] > 0.06

        result = {
            "ice_detected":       ice_detected,
            "ice_depth":          round(ice_depth, 3),
            "feldspar_detected":  feldspar_detected,
            "oh_present":         oh_present,
            "safe_to_sinter":     not ice_detected,  # ice requires a different protocol
            "sensor":             "SWIR-C15713",
        }
        print(f"[SWIR] Ice: {'YES ⚠' if ice_detected else 'no'} | "
              f"Feldspar: {'yes' if feldspar_detected else 'no'} | "
              f"Safe to sinter: {'yes' if result['safe_to_sinter'] else 'NO'}")
        return result


# ── MICRO-LIBS SPECTROMETER ───────────────────────────────────
class MicroLIBS:
    """
    Hamamatsu C12880MA micro-spectrometer for LIBS
    Range: 340-850nm · Mass: 5 grams · Interface: SPI

    LIBS principle:
    1. Short laser pulse (µs) on sample → plasma
    2. C12880MA reads atomic emission lines
    3. RP2350 calculates the oxide composition
    4. Sends only the result via CAN (not the raw spectrum)

    TECHNICAL NOTE:
    The existing 808nm CW diode laser requires a pulse driver
    for LIBS. Short current spikes (10-500µs, high current density)
    generate enough energy for plasma at 1mm distance.
    In vacuum the plasma threshold is lower → higher chance of success.
    Validation required in the experimental phase.

    Mass: 5 grams
    """

    # C12880MA pixel-wavelength table (simplified)
    # 288 pixels from 340nm to 850nm
    N_PIXELS = 288
    WL_START  = 340.0  # nm
    WL_END    = 850.0  # nm
    WL_STEP   = (WL_END - WL_START) / N_PIXELS  # ~1.77 nm/pixel

    # Reference emission peaks per element (nm) + pixel index
    EMISSION_PIXELS = {
        "Si":  [int((288.2 - WL_START) / WL_STEP),
                int((251.6 - WL_START) / WL_STEP)],
        "Al":  [int((308.2 - WL_START) / WL_STEP),
                int((309.3 - WL_START) / WL_STEP)],
        "Ca":  [int((393.4 - WL_START) / WL_STEP),
                int((396.8 - WL_START) / WL_STEP)],
        "Fe":  [int((374.5 - WL_START) / WL_STEP),
                int((438.4 - WL_START) / WL_STEP)],
        "Mg":  [int((279.6 - WL_START) / WL_STEP)],
        "Ti":  [int((337.3 - WL_START) / WL_STEP)],
    }

    # Oxide-element conversion (stoichiometric)
    OXIDE_FACTORS = {
        "SiO2":  ("Si",  2.139),
        "Al2O3": ("Al",  1.890),
        "CaO":   ("Ca",  1.399),
        "FeO":   ("Fe",  1.286),
        "MgO":   ("Mg",  1.658),
        "TiO2":  ("Ti",  1.668),
    }

    def __init__(self, palm_id: int = 1):
        self.palm_id    = palm_id
        self._n_shots   = 3     # number of LIBS pulses for average
        self._delay_ms  = 2     # ms between pulses (cooling)

    def _trigger_laser_pulse(self):
        """
        Activate short laser pulse for LIBS plasma.
        Pulse driver sends a high-current µs pulse to the L1 diode.
        TECHNICAL NOTE: this is experimental — see module docstring.
        """
        libs_pulse.value(1)
        time.sleep_us(50)    # 50µs puls
        libs_pulse.value(0)
        time.sleep_us(500)   # Wait for plasma emission

    def _read_spectrum(self) -> list:
        """
        Read out C12880MA spectrum via SPI.
        Return: list of 288 floats (ADC intensities).
        """
        libs_trigger.value(1)   # Start integration
        time.sleep_us(100)      # Integratietijd 100µs
        libs_trigger.value(0)

        # Clock out 288 pixels via SPI
        libs_cs.value(0)
        raw = spi.read(self.N_PIXELS * 2)  # 2 bytes per pixel
        libs_cs.value(1)

        spectrum = []
        for i in range(self.N_PIXELS):
            val = (raw[i*2] << 8 | raw[i*2+1]) / 65535.0
            spectrum.append(val)
        return spectrum

    def _extract_element_intensities(self, spectrum: list) -> dict:
        """
        Extract emission intensity per element from spectrum.
        Uses peak selection at known emission wavelengths.
        """
        intensities = {}
        for element, pixels in self.EMISSION_PIXELS.items():
            # Take maximum of known emission peaks
            vals = []
            for px in pixels:
                if 0 <= px < len(spectrum):
                    # Local maximum around peak pixel
                    window = spectrum[max(0, px-2):min(len(spectrum), px+3)]
                    vals.append(max(window) if window else 0.0)
            intensities[element] = max(vals) if vals else 0.0
        return intensities

    def _calibrate_to_oxides(self, intensities: dict) -> dict:
        """
        Convert element intensities to oxide weight percentages.
        Simplified model — accurate calibration with
        reference standards required after the first build.
        """
        # Total intensity as normalisation factor
        total = sum(intensities.values()) or 1.0

        # Element fractions (normalised)
        fractions = {el: val / total for el, val in intensities.items()}

        # Convert to oxides
        oxides = {}
        for oxide, (element, factor) in self.OXIDE_FACTORS.items():
            fraction = fractions.get(element, 0.0)
            oxides[oxide] = round(fraction * factor * 100, 1)

        # Normalize to 100%
        total_oxide = sum(oxides.values()) or 1.0
        oxides = {k: round(v / total_oxide * 100, 1)
                  for k, v in oxides.items()}
        return oxides

    def measure(self) -> dict:
        """
        Full LIBS measurement pipeline.
        Multiple shots → average spectrum → oxide composition.

        Return: compressed oxide array for CAN bus.
        Raw spectra stay local.
        """
        print(f"[LIBS] Start measurement ({self._n_shots} shots)...")
        all_spectra = []

        for shot in range(self._n_shots):
            self._trigger_laser_pulse()
            spectrum = self._read_spectrum()
            all_spectra.append(spectrum)
            time.sleep_ms(self._delay_ms)

        # Average spectrum
        avg = [sum(s[i] for s in all_spectra) / len(all_spectra)
               for i in range(self.N_PIXELS)]

        # Extraction and calculation
        intensities = self._extract_element_intensities(avg)
        oxides      = self._calibrate_to_oxides(intensities)

        # Peary highland check
        is_anorthosite = (oxides.get("SiO2",  0) > 40 and
                          oxides.get("Al2O3", 0) > 15)
        has_iron       = oxides.get("FeO",    0) > 5

        result = {
            "oxides_pct":      oxides,
            "is_anorthosite":  is_anorthosite,
            "has_iron_oxide":  has_iron,
            "sensor":          "LIBS-C12880MA",
            "shots":           self._n_shots,
        }

        print(f"[LIBS] SiO2:{oxides.get('SiO2',0):.0f}% "
              f"Al2O3:{oxides.get('Al2O3',0):.0f}% "
              f"CaO:{oxides.get('CaO',0):.0f}% "
              f"FeO:{oxides.get('FeO',0):.0f}%")
        return result

    def adapt_sinter_protocol(self, oxides: dict) -> dict:
        """
        Adapt sinter protocol in real time based on LIBS result.
        Higher Al2O3 = higher melting point = longer L1 pulse needed.
        More FeO = more NIR absorption = a shorter L1 pulse suffices.
        """
        al2o3 = oxides.get("Al2O3", 24)   # Peary default
        feo   = oxides.get("FeO",   5)

        # Base pulse 300ms (Peary highland default)
        l1_pulse_ms = 300

        # Higher Al2O3 = higher melting point
        if al2o3 > 30:
            l1_pulse_ms += 80   # Extra time needed
        elif al2o3 < 15:
            l1_pulse_ms -= 50   # Lower melting point

        # More FeO = more NIR absorption = less pulse needed
        if feo > 10:
            l1_pulse_ms -= 60
        elif feo < 3:
            l1_pulse_ms += 40

        l1_pulse_ms = max(100, min(600, l1_pulse_ms))  # Limits

        # Adjust anneal ramp
        # Higher Al2O3 = more thermal stress = slower cooling
        anneal_ramp = 0.012  # default duty/s
        if al2o3 > 30:
            anneal_ramp = 0.008   # slower
        elif feo > 10:
            anneal_ramp = 0.015   # can be faster

        protocol = {
            "l1_pulse_ms":   l1_pulse_ms,
            "anneal_ramp":   anneal_ramp,
            "adapted_for":   oxides,
        }
        print(f"[LIBS] Protocol adjusted: L1={l1_pulse_ms}ms "
              f"ramp={anneal_ramp:.3f}")
        return protocol


# ── INTEGRATED PALM SENSOR SUITE ──────────────────────────
class PalmSensorSuite:
    """
    Manages all sensors in one palm:
    - SWIR spectrometer (pre-sinter check)
    - Micro-LIBS (oxide composition)
    - MLX90614 (thermal, already present)

    Dataflow:
    1. SWIR → ice and moisture check → go/no-go sinter
    2. LIBS → oxide composition → protocol adaptation
    3. Results → CAN bus to Pi5 (compressed)
    """

    def __init__(self, palm_id: int, can_uart):
        self.palm_id = palm_id
        self.uart    = can_uart
        self.swir    = SWIRSpectrometer()
        self.libs    = MicroLIBS(palm_id)

    def pre_sinter_check(self) -> dict:
        """
        Run full pre-sinter analysis.
        Return: summarized go/no-go with protocol parameters.
        """
        print(f"\n[PALM-{self.palm_id}] Pre-sinter spectroscopic check")
        print(f"[PALM-{self.palm_id}] SWIR scan...")
        swir_result = self.swir.analyse()

        if not swir_result.get("safe_to_sinter", True):
            print(f"[PALM-{self.palm_id}] ⚠ SWIR: ice present — sinter adjusted")

        print(f"[PALM-{self.palm_id}] LIBS measurement...")
        libs_result = self.libs.measure()

        # Adapt protocol to LIBS data
        protocol = self.libs.adapt_sinter_protocol(
            libs_result.get("oxides_pct", {}))

        # Summary for CAN bus
        summary = {
            "palm":        self.palm_id,
            "ice":         swir_result.get("ice_detected", False),
            "safe":        swir_result.get("safe_to_sinter", True),
            "oxides":      libs_result.get("oxides_pct", {}),
            "l1_pulse_ms": protocol["l1_pulse_ms"],
            "anneal_ramp": protocol["anneal_ramp"],
        }

        # Send compressed data to Pi5 via UART → CAN
        import json
        self.uart.write(f"SPEC:{json.dumps(summary)}\n")
        print(f"[PALM-{self.palm_id}] Spectro sent to Pi5")
        return summary
