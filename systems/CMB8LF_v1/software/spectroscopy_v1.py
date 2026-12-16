# ============================================================
# CMB8LF v1 — spectroscopy_v1.py
# Layered Spectroscopic Sensor Suite
# Layer 1: HSI hyperspectrale camera (Pi5)
# Layer 2: SWIR MEMS-FPI spectrometer (Palm RP2350)
# Layer 3: Micro-LIBS atomic analysis (Palm RP2350)
#
# Data architecture:
#   Raw spectral data NEVER over CAN bus
#   Local processing → only mineral percentages via CAN
#   Format: {"SiO2": 45.2, "Al2O3": 34.1, "CaO": 12.3, ...}
#
# Platform: Pi5 (Python 3.x) — for HSI processing
# Proprietary · All rights reserved · Chrystal Moon Base · 2026
# ============================================================

import numpy as np
import time
import json
from typing import Optional

# ── HSI HYPERSPECTRAL CAMERA (Pi5 · USB3) ──────────────────
# Hardware: Ximea xiSpec / Imec mosaic snapshot sensor
# Interface: USB3 directly on Pi5
# Processing: local mineralogical map via spectral unmixing

class HSICamera:
    """
    Hyperspectral micro-camera interface.
    Generates real-time mineralogical map of surroundings.
    Output is used by SLAM for route planning.

    Spectral range: ~470-900nm (Imec mosaic filter array)
    Resolution: snapshot (no line scan required)
    Framerate: 5-15 fps depending on resolution
    Mass: <30 grams
    """

    # Spectral signatures of Peary highland minerals (normalised)
    # Based on USGS Spectral Library + lunar sample data
    MINERAL_SIGNATURES = {
        "anorthosite":  [0.82, 0.85, 0.88, 0.90, 0.88, 0.84],  # high albedo, flat
        "ilmenite":     [0.12, 0.13, 0.14, 0.15, 0.16, 0.17],  # dark, FeTiO3
        "pyroxene":     [0.35, 0.38, 0.42, 0.48, 0.45, 0.40],  # absorption ~900nm
        "ice_h2o":      [0.70, 0.72, 0.65, 0.55, 0.48, 0.42],  # H2O absorption
        "basalt_mare":  [0.25, 0.28, 0.32, 0.35, 0.33, 0.30],  # darker
    }

    BAND_CENTERS_NM = [470, 530, 580, 650, 750, 860]

    def __init__(self, device_id: int = 0):
        self.device_id = device_id
        self._cam      = None
        self._online   = False

    def connect(self) -> bool:
        """Connect to Ximea xiSpec camera via USB3."""
        try:
            from ximea import xiapi
            self._cam = xiapi.Camera()
            self._cam.open_device_by_id(self.device_id)
            self._cam.set_exposure(15000)     # 15ms exposure time
            self._cam.set_gain(0)
            self._cam.start_acquisition()
            self._online = True
            print("[HSI] Ximea xiSpec connected")
            return True
        except ImportError:
            print("[HSI] Ximea SDK not found — simulation mode")
            self._online = False
            return False
        except Exception as e:
            print(f"[HSI] Verbindingsfout: {e}")
            return False

    def capture_cube(self) -> Optional[np.ndarray]:
        """
        Capture spectral datacube.
        Return: array (H, W, bands) or None on error.
        """
        if not self._online:
            return self._simulate_cube()
        try:
            img = xiapi.Image()
            self._cam.get_image(img)
            data = img.get_image_data_numpy()
            # Demosaic spectral channels from mosaic pattern
            return self._demosaic_spectral(data)
        except Exception as e:
            print(f"[HSI] Capture error: {e}")
            return None

    def _demosaic_spectral(self, raw: np.ndarray) -> np.ndarray:
        """
        Extract spectral channels from Imec mosaic sensor pattern.
        Imec 4x4 tile = 16 spectral channels per 4x4 pixel block.
        """
        h, w = raw.shape
        bands = 6  # simplified for this use
        cube = np.zeros((h//4, w//4, bands), dtype=np.float32)
        for b in range(bands):
            row, col = divmod(b, 4)
            cube[:, :, b] = raw[row::4, col::4].astype(np.float32) / 65535.0
        return cube

    def _simulate_cube(self) -> np.ndarray:
        """Simulated datacube for testing without hardware."""
        cube = np.random.uniform(0.3, 0.9, (64, 64, 6)).astype(np.float32)
        # Add anorthosite signature in the centre
        cx, cy = 32, 32
        for b, val in enumerate(self.MINERAL_SIGNATURES["anorthosite"]):
            cube[cx-5:cx+5, cy-5:cy+5, b] = val + np.random.normal(0, 0.02)
        return cube

    def analyse_mineralogy(self, cube: np.ndarray) -> dict:
        """
        Calculate a mineralogical map via spectral unmixing.
        Uses linear mixing model: spectrum = sum(fraction_i × signature_i)

        Return: dict with pixel map per mineral + dominant mineral
        """
        h, w, bands = cube.shape
        minerals = list(self.MINERAL_SIGNATURES.keys())
        n_minerals = len(minerals)

        # Eindmembers matrix
        A = np.array([self.MINERAL_SIGNATURES[m]
                      for m in minerals]).T  # (bands, n_minerals)

        # Calculate fractional abundance per pixel (least squares)
        fractions = np.zeros((h, w, n_minerals), dtype=np.float32)
        for i in range(h):
            for j in range(w):
                pixel = cube[i, j, :]
                result, _, _, _ = np.linalg.lstsq(A, pixel, rcond=None)
                result = np.clip(result, 0, 1)
                if result.sum() > 0:
                    result /= result.sum()  # normalize to 100%
                fractions[i, j, :] = result

        # Average fractions for whole scene
        mean_fractions = fractions.mean(axis=(0, 1))

        mineralogy = {
            minerals[i]: round(float(mean_fractions[i]) * 100, 1)
            for i in range(n_minerals)
        }
        dominant = max(mineralogy, key=mineralogy.get)

        return {
            "mineralogy_pct":  mineralogy,
            "dominant":        dominant,
            "ice_detected":    mineralogy.get("ice_h2o", 0) > 5.0,
            "ilmenite_pct":    mineralogy.get("ilmenite", 0),
            "timestamp":       time.time(),
        }

    def get_slam_labels(self) -> dict:
        """
        Full pipeline: capture → analysis → SLAM labels.
        Output directly usable for Pi5 SLAM route planning.
        """
        cube = self.capture_cube()
        if cube is None:
            return {}
        result = self.analyse_mineralogy(cube)
        print(f"[HSI] Dominant: {result['dominant']} | "
              f"Ice: {'YES' if result['ice_detected'] else 'no'} | "
              f"Ilmenite: {result['ilmenite_pct']:.1f}%")
        return result

    def disconnect(self):
        if self._cam and self._online:
            self._cam.stop_acquisition()
            self._cam.close_device()
        print("[HSI] Connection closed")


# ── MINERALOGY INTEGRATION WITH SLAM ──────────────────────────

class MineralogyMapper:
    """
    Integrates HSI mineralogical data with SLAM map.
    Marks ISRU-interesting zones for autonomous navigation.
    Runs on Pi5 as a background task.
    """

    PRIORITY_THRESHOLDS = {
        "ice_h2o":    5.0,    # >5% ice → high ISRU priority
        "ilmenite":   10.0,   # >10% ilmenite → oxygen-extraction potential
        "anorthosite": 60.0,  # >60% anorthosite → good sinter location
    }

    def __init__(self, hsi: HSICamera):
        self.hsi    = hsi
        self.map    = {}  # {(x,y): mineralogy_result}
        self._zones = []  # list of ISRU-interesting zones

    def update_map(self, robot_x: float, robot_y: float):
        """Update mineralogical map at current robot position."""
        result = self.hsi.get_slam_labels()
        if not result:
            return
        self.map[(round(robot_x, 1), round(robot_y, 1))] = result
        self._classify_zone(robot_x, robot_y, result)

    def _classify_zone(self, x: float, y: float, result: dict):
        """Classify zone as ISRU-interesting."""
        min_map = result.get("mineralogy_pct", {})
        priority = 0

        if min_map.get("ice_h2o", 0) > self.PRIORITY_THRESHOLDS["ice_h2o"]:
            priority = 10  # highest priority
        elif min_map.get("ilmenite", 0) > self.PRIORITY_THRESHOLDS["ilmenite"]:
            priority = 7
        elif min_map.get("anorthosite", 0) > self.PRIORITY_THRESHOLDS["anorthosite"]:
            priority = 5   # good sinter material

        if priority > 0:
            self._zones.append({
                "x": x, "y": y,
                "priority": priority,
                "mineralogy": min_map,
            })
            print(f"[MAPPER] ISRU zone found @ ({x:.1f}, {y:.1f}) "
                  f"priority {priority} — {result['dominant']}")

    def get_next_target(self) -> Optional[dict]:
        """Return highest-priority ISRU zone for navigation."""
        if not self._zones:
            return None
        return max(self._zones, key=lambda z: z["priority"])

    def export_to_slam(self) -> list:
        """Export all zones as SLAM waypoints."""
        return sorted(self._zones,
                      key=lambda z: z["priority"], reverse=True)
