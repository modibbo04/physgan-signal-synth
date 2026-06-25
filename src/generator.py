"""Physics-informed signal synthesis (PhysGAN-inspired)."""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np


@dataclass
class SignalConfig:
    frequency: float = 1.0
    amplitude: float = 1.0
    damping: float = 0.1
    sample_rate: int = 100
    duration: float = 2.0


class PhysGANGenerator:
    """Generate damped oscillatory signals constrained by physics equations."""

    def synthesize(self, cfg: SignalConfig) -> dict:
        t = np.linspace(0, cfg.duration, int(cfg.sample_rate * cfg.duration))
        signal = cfg.amplitude * np.exp(-cfg.damping * t) * np.sin(2 * math.pi * cfg.frequency * t)
        energy = float(np.sum(signal ** 2) / len(signal))
        return {
            "timestamps": t.tolist(),
            "signal": signal.tolist(),
            "metadata": {
                "frequency": cfg.frequency,
                "amplitude": cfg.amplitude,
                "damping": cfg.damping,
                "energy": energy,
            },
        }

    def apply_noise(self, signal: list[float], noise_level: float = 0.05) -> list[float]:
        arr = np.array(signal)
        noisy = arr + np.random.normal(0, noise_level, size=arr.shape)
        return noisy.tolist()
