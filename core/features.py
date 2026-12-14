# core/features.py

import pandas as pd

from data_access.contracts import AlignedDay


def build_event_table(aligned_days: list[AlignedDay]) -> pd.DataFrame:
    """
    From the aligned table we extract, using pandas, the special days,
    and then from the special days get the hikes, and the cuts.
    """
    df = pd.DataFrame(
        {
            "date": [d.trade_date for d in aligned_days],
            "close": [d.close_price for d in aligned_days],
            "rate": [d.cbr_rate for d in aligned_days],
        }
    )

    df["rate"] = df["rate"].astype(float)

    df["ret"] = df["close"].pct_change()
    df["rate_change"] = df["rate"].diff()

    df["has_rate"] = df["rate"].notna()
    df["is_event"] = df["rate_change"].fillna(0) != 0
    df["is_hike"] = df["is_event"] & (df["rate_change"] > 0)
    df["is_cut"] = df["is_event"] & (df["rate_change"] < 0)
    df["is_ordinary"] = df["has_rate"] & ~df["is_event"]

    return df
