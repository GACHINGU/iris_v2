# core/test_event_study.py

import pandas as pd

from core.event_study import detection_rate
from core.event_study import shuffle_p_value


def test_shuffle_p_value_is_one_when_special_days_look_ordinary() -> None:
    """
    These test, first creates special days looking identically to ordinary days,
    then checks if the p-value is one. Meaning special days looked exactly like
    normal days. No luck,
    """
    pool = pd.Series([0.5] * 50)
    event = pd.Series([0.5] * 5)

    assert shuffle_p_value(event, pool, n_draws=100) == 1.0


def test_shuffle_p_value_is_zero_when_special_days_are_far_from_a_flat_pool() -> None:
    """
    These test, creates special days that wiggle very differently from ordinary ones,
    Then checks if random groups of ordinary days can reach the special days wiggles
    and asserts that the p-value is 0.0, meaning the special days are as far from a
    flat pool.
    """
    pool = pd.Series([0.0] * 50)
    event = pd.Series([1.0] * 5)

    assert shuffle_p_value(event, pool, n_draws=100) == 0.0


def test_detection_rate_is_one_when_a_real_coin_sits_in_a_flat_pool() -> None:
    """
    These test checks whether when a real coin is placed, that is far from
    normal, the metal detector beeps in all trials. 100%.
    """
    pool = pd.Series([0.0] * 50)

    assert (
        detection_rate(pool_returns=pool, coin=0.5, n=5, trials=20, n_draws=100) == 1.0
    )


def test_detection_rate_is_zero_when_there_is_no_coin() -> None:
    """
    We are testing that our metal detector, does not actually capture anything
    when there is no coin.
    """
    pool = pd.Series([0.0] * 50)

    assert (
        detection_rate(pool_returns=pool, coin=0.0, n=5, trials=20, n_draws=100) == 0.0
    )
