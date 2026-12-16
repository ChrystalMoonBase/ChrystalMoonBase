# CMB-R1 Scale Model — pca9685.py
# PCA9685 16-channel PWM driver with failsafe
# MicroPython · Proprietary, all rights reserved

import time
from machine import I2C

_MODE1     = 0x00
_MODE2     = 0x01
_PRESCALE  = 0xFE
_LED0_ON_L = 0x06
_ALL_LED   = 0xFA

# MODE2 bits
_OUTDRV = 0x04   # totem-pole outputs (standard for servos)
_OCH    = 0x08   # output change on ACK (faster)

class PCA9685:
    """
    PCA9685 16-channel PWM servo driver.
    Includes failsafe: set_all_off() sets all outputs to 0% PWM.
    Servo power does NOT run via this board — PWM signal only.
    """
    def __init__(self, i2c: I2C, addr: int = 0x40):
        self.i2c  = i2c
        self.addr = addr
        self._freq = 50
        self._reset()

    # ── Internal I2C operations ────────────────────────────────────────────────

    def _write(self, reg, val):
        self.i2c.writeto_mem(self.addr, reg, bytes([val & 0xFF]))

    def _read(self, reg) -> int:
        return self.i2c.readfrom_mem(self.addr, reg, 1)[0]

    def _reset(self):
        """Hardware reset + set OUTDRV for servo compatibility."""
        self._write(_MODE1, 0x00)       # normal mode
        time.sleep_ms(5)
        self._write(_MODE2, _OUTDRV)    # totem-pole, servo-correct
        time.sleep_ms(2)

    # ── Frequency ────────────────────────────────────────────────────────────

    def set_freq(self, freq_hz: int):
        """
        Set PWM frequency for all channels.
        Servos: 50 Hz. Do not go above 60 Hz for MG996R/SG90.
        """
        self._freq = freq_hz
        prescale = int(25_000_000 / (4096 * freq_hz) - 1 + 0.5)
        prescale = max(3, min(255, prescale))

        old = self._read(_MODE1)
        self._write(_MODE1, (old & 0x7F) | 0x10)   # sleep
        self._write(_PRESCALE, prescale)
        self._write(_MODE1, old & ~0x10)             # wake
        time.sleep_ms(5)
        self._write(_MODE1, old | 0x80)              # restart

    # ── Kanaalcontrole ────────────────────────────────────────────────────────

    def set_channel(self, ch: int, on: int, off: int):
        """Set raw 12-bit on/off ticks for one channel (0–15)."""
        if not 0 <= ch <= 15:
            raise ValueError(f"Channel {ch} out of range 0-15")
        base = _LED0_ON_L + 4 * ch
        self.i2c.writeto_mem(self.addr, base, bytes([
            on  & 0xFF, (on  >> 8) & 0x0F,
            off & 0xFF, (off >> 8) & 0x0F,
        ]))

    def set_us(self, ch: int, us: int, freq: int = None):
        """
        Set pulse width in microseconds for one channel.
        Does not use safe_pulse here — that is the responsibility of the Servo class.
        """
        f = freq or self._freq
        period_us = 1_000_000 // f
        ticks = int(us * 4096 / period_us)
        ticks = max(0, min(4095, ticks))
        self.set_channel(ch, 0, ticks)

    # ── FAILSAFE ─────────────────────────────────────────────────────────────

    def set_all_off(self):
        """
        FAILSAFE: set all 16 channels to 0% PWM.
        Servos lose drive but hold position through friction.
        Call on:
          - emergency stop
          - spanningsdrop
          - exception in main loop
          - WiFi disconnect (optional)
        """
        # ALL_LED_OFF register: bit 12 HIGH = fully off
        self.i2c.writeto_mem(self.addr, _ALL_LED,
                             bytes([0x00, 0x00, 0x00, 0x10]))

    def set_all_on(self):
        """Clear emergency state — all channels back to 0 ticks (neutral PWM)."""
        self.i2c.writeto_mem(self.addr, _ALL_LED,
                             bytes([0x00, 0x00, 0x00, 0x00]))

    # ── Diagnostics ───────────────────────────────────────────────────────────

    def ping(self) -> bool:
        """Returns True if the PCA9685 is reachable on I2C."""
        try:
            self._read(_MODE1)
            return True
        except OSError:
            return False

    def get_freq(self) -> int:
        return self._freq

    def __repr__(self):
        return f"PCA9685(addr=0x{self.addr:02X} freq={self._freq}Hz)"
