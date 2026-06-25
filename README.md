# physgan-signal-synth

**Physics-informed GAN (PhysGAN)** inspired signal synthesis service. Generate damped oscillatory waveforms constrained by physical equations — useful for digital twin and sensor simulation.

Inspired by PHYS_GAN research on physics-constrained generative models.

## Features

- Damped harmonic oscillator signal generation
- Optional noise injection for realistic sensor data
- REST API with FastAPI
- Docker deployment

## Quick Start

```bash
pip install -r requirements.txt
uvicorn src.api:app --port 8001 --reload
```

## License

MIT
