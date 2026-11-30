"""sync.carry_legs: a one-account TWS grab keeps the other account's option legs visible."""
from __future__ import annotations

from src.sync import carry_legs

HDR = ["date", "account", "ticker", "right", "strike", "expiry", "qty"]


def test_carries_newest_unexpired_legs_redated():
    tab = [
        HDR,
        ["2026-11-28T01:00", "sarah", "AAA", "P", "10", "20261218", "-1"],   # older day: dropped
        ["2026-11-29T01:00", "sarah", "BBB", "P", "20", "20261218", "-1"],
        ["2026-11-29T01:00", "sarah", "CCC", "C", "30", "20261127", "-1"],   # expired: dropped
        ["2026-11-29T01:00", "sarah", "DDD", "C", "40", "20261130", "-1"],   # expires today: kept
        ["2026-11-29T01:00", "caspar", "EEE", "P", "5", "20261218", "-1"],   # other account
    ]
    got = carry_legs(tab, "sarah", "2026-11-30T234154")
    assert [r[2] for r in got] == ["BBB", "DDD"]
    assert all(r[0] == "2026-11-30T234154" for r in got)
    assert got[0][1:] == tab[2][1:]


def test_empty_or_unknown_account():
    assert carry_legs([], "sarah", "2026-11-30T00") == []
    assert carry_legs([HDR], "sarah", "2026-11-30T00") == []
    assert carry_legs([HDR, ["2026-11-29", "caspar", "X", "P", "1", "20261218", "-1"]], "sarah", "2026-11-30T00") == []
