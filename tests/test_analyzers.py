import pytest
from src.ts_processor import TemperatureSeries


def test_len_and_iter():
    s = TemperatureSeries.from_raw_temperatures([1.0, 2.0, 3.0])
    assert len(s) == 3
    assert [p["temperature"] for p in s] == [1.0, 2.0, 3.0]


def test_stats():
    s = TemperatureSeries.from_raw_temperatures([0.0, 10.0])
    st = s.stats()
    assert st["min"] == 0.0 and st["max"] == 10.0
    assert st["mean"] == 5.0


def test_empty_raises():
    s = TemperatureSeries([])
    with pytest.raises(ValueError):
        s.mean()