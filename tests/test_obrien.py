"""The SS Jeremiah O'Brien exhibit config: who answers, when they think it is, and what is remembered."""

from datetime import datetime

from cellmate_pi.config import ROOT, load
from cellmate_pi.personas import Directory


class NoMemory:
    def call_snapshot(self, *args, **kwargs):
        return 0, 0, (), ()


def directory():
    return Directory(load(ROOT / "config" / "obrien.toml"))


def test_lines():
    d = directory()
    assert [d.resolve(n) for n in (1, 2, 3, 4, 5, 6)] == [1, 2, 3, 4, 5, 6]
    assert d.resolve(7) is None and d.resolve(8) is None
    assert d.resolve(9) in range(2, 7)


def test_characters_live_in_their_own_time():
    d = directory()
    for n in range(1, 7):
        p = d.persona(n, NoMemory(), now=datetime(2026, 12, 23, 14, 0))
        assert "2026" not in p.instructions
        assert "Bellweather" not in p.instructions and "Cellmate" not in p.instructions
        assert p.voice == d.cast_voices[p.name]


def test_sparks_is_on_the_normandy_run():
    p = directory().persona(1, NoMemory(), now=datetime(2026, 12, 23, 14, 0))
    assert "August 15, 1944" in p.instructions and "Normandy" in p.instructions


def test_operator_reads_the_ship_directory():
    op = directory().operator()
    assert op.name == "Operator" and "Wren" in op.instructions
    assert not directory().cfg.party_line.local_operator  # the recorded clip is upstream's cast
    assert "dial one" in op.greeting and "Captain Mulzac, dial six" in op.greeting


def test_public_phone_keeps_nothing():
    cfg = load(ROOT / "config" / "obrien.toml")
    assert cfg.memory.mode == "off" and not cfg.memory.send_prior
    assert not cfg.chisme.enabled
