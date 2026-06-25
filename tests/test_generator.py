from src.generator import PhysGANGenerator, SignalConfig


def test_synthesize():
    gen = PhysGANGenerator()
    out = gen.synthesize(SignalConfig())
    assert len(out["signal"]) > 0
    assert out["metadata"]["energy"] >= 0
