import pandas as pd
import numpy as np

#Generate portfolio weights

def generate_weights(monthly_tri, lookback, top_k):

    if lookback < 1:
        raise ValueError("Lookback must be positive.")

    if not 1 <= top_k <= len(monthly_tri.columns):
        raise ValueError("Invalid number of selected sectors.")

    monthly_tri = monthly_tri.sort_index().sort_index(axis=1)

    momentum = monthly_tri.pct_change(
        periods=lookback,
        fill_method=None
    )

    ranks = momentum.rank(
        axis=1,
        ascending=False,
        method="first"
    )

    weights = (ranks <= top_k).astype(float) / top_k

    valid = momentum.notna().all(axis=1)

    weights.loc[~valid] = np.nan

    return weights.shift(1)


#Calculate traded fraction

def calculate_traded_fraction(weights, returns):

    if not weights.index.equals(returns.index):
        raise ValueError("Dates are not aligned.")

    if not weights.columns.equals(returns.columns):
        raise ValueError("Asset columns are not aligned.")

    gross_returns = (
        weights * returns
    ).sum(axis=1)

    ending_weights = (
        weights * (1 + returns)
    ).div(1 + gross_returns, axis=0)

    previous_weights = ending_weights.shift(1)

    previous_weights.iloc[0] = 0.0

    return (
        weights - previous_weights
    ).abs().sum(axis=1)

#Generalized backtesting engine

def backtest_strategy(
    monthly_tri,
    execution_returns,
    lookback,
    top_k,
    dates,
    cost_bps=10
):

    weights = generate_weights(
        monthly_tri,
        lookback,
        top_k
    ).loc[dates]

    returns = execution_returns.loc[
        dates,
        weights.columns
    ]

    assert weights.notna().all().all()
    assert returns.notna().all().all()
    assert np.allclose(weights.sum(axis=1), 1)

    gross_returns = (
        weights * returns
    ).sum(axis=1)

    traded = calculate_traded_fraction(
        weights,
        returns
    )

    costs = traded * cost_bps / 10000

    net_returns = (
        (1 - costs)
        * (1 + gross_returns)
        - 1
    )

    return net_returns