"""Every folder in casts/ must load and be dialable."""

from dataclasses import replace
from datetime import datetime

import pytest

from cellmate_pi.config import ROOT, load
from cellmate_pi.personas import Directory

VOICES = {"alloy", "ash", "ballad", "coral", "echo", "sage", "shimmer", "verse", "marin", "cedar"}


class NoMemory:
    def call_snapshot(self, *args, **kwargs):
        return 0, 0, (), ()


@pytest.mark.parametrize("name", sorted(p.parent.name for p in ROOT.glob("casts/*/cast.toml")))
def test_cast_loads(name):
    cfg = load(ROOT / "config" / "obrien.toml")
    party = replace(cfg.party_line, roster=f"casts/{name}/cast.toml", shared=f"casts/{name}/shared.md")
    d = Directory(replace(cfg, party_line=party))
    assert d.host and set(d.characters) == {2, 3, 4, 5, 6}
    for dial in range(1, 7):
        persona = d.persona(dial, NoMemory(), now=datetime(2026, 12, 24, 22, 0))
        assert persona.voice in VOICES and persona.greeting and "Cellmate" not in persona.instructions
    assert "dial one" in d.operator().greeting and d.operator().voice in VOICES
