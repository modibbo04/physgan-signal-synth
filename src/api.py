from fastapi import FastAPI
from pydantic import BaseModel

from src.generator import PhysGANGenerator, SignalConfig

app = FastAPI(title="PhysGAN Signal Synth", version="1.0.0")
gen = PhysGANGenerator()


class SynthRequest(BaseModel):
    frequency: float = 1.0
    amplitude: float = 1.0
    damping: float = 0.1
    sample_rate: int = 100
    duration: float = 2.0
    noise_level: float = 0.0


@app.get("/health")
def health():
    return {"status": "ok", "service": "physgan-signal-synth"}


@app.post("/v1/synthesize")
def synthesize(req: SynthRequest):
    cfg = SignalConfig(
        frequency=req.frequency,
        amplitude=req.amplitude,
        damping=req.damping,
        sample_rate=req.sample_rate,
        duration=req.duration,
    )
    result = gen.synthesize(cfg)
    if req.noise_level > 0:
        result["signal"] = gen.apply_noise(result["signal"], req.noise_level)
    return result
