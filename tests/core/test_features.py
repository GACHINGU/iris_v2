# tests/core/features.py

from datetime import date

import pytest

from core.features import build_event_table
from data_access.contracts import AlignedDay


def test_build_event_table_marks_hikes_cuts_and_ordinary_days() -> None:
    """
    These function checks whether build_event_table, correctly identifies,
    special days and ordinary days.
    """
    days = [
        AlignedDay(trade_date=date(2020, 1, 1), close_price=10.0, cbr_rate=None),
        AlignedDay(trade_date=date(2020, 1, 2), close_price=11.0, cbr_rate=8.0),
        AlignedDay(trade_date=date(2020, 1, 3), close_price=11.0, cbr_rate=8.0),
        AlignedDay(trade_date=date(2020, 1, 4), close_price=12.1, cbr_rate=7.5),
        AlignedDay(trade_date=date(2020, 1, 5), close_price=12.1, cbr_rate=8.5),
    ]

    table = build_event_table(days)

    assert table["is_event"].to_list() == [False, False, False, True, True]
    assert table["is_cut"].to_list() == [False, False, False, True, False]
    assert table["is_hike"].to_list() == [False, False, False, False, True]
    assert table["is_ordinary"].to_list() == [False, True, True, False, False]
    assert table["ret"].iloc[1] == pytest.approx(0.1)


def test_build_event_table_copes_when_no_day_has_rate() -> None:
    """
    These function checks whether build_event_table survives and doesn't
    crash when every day has no rate.
    """
    days = [
        AlignedDay(trade_date=date(2020, 1, 1), close_price=10.0, cbr_rate=None),
        AlignedDay(trade_date=date(2020, 1, 2), close_price=11.0, cbr_rate=None),
    ]

    table = build_event_table(days)

    assert table["is_event"].sum() == 0
    assert table["is_ordinary"].sum() == 0
