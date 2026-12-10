# core/event_study.py

import pandas as pd


def shuffle_p_value(
    events_returns: pd.Series, pool_returns: pd.Series, n_draws: int = 5000
) -> float:
    """
    These functions takes the percentage change of KCB prices on special days
    i.e. (when CBR rates changed), and ordinary changes when rates were
    unchanged, similar, and checks whether the changes on the special days are
    special or just explained by luck, are the changes on the special days,
    achieved by any random group thats on normal days, if the random normal
    groups can go as far as the changes in the special days, then luck might
    explain the movements. But No detection doesn't mean no reaction.
    """
    n = len(events_returns)  # getting the length of the special days
    pool_mean = pool_returns.mean()  # getting the mean range of normal days
    real_gap = abs(events_returns.mean() - pool_mean)  # distance from the normal
    draws = pd.Series(
        [pool_returns.sample(n, random_state=i).mean() for i in range(n_draws)]
    )  # getting any random groups
    p_value = (abs(draws - pool_mean) >= real_gap).mean()
    return p_value
