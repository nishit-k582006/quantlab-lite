import pandas as pd
import numpy as np
import pytest

from src.strategy import (
    generate_weights,
    calculate_traded_fraction,
    backtest_strategy
)

def test_momentum_signal_timing():

    dates = pd.date_range(
        "2020-01-31",
        periods=4,
        freq="ME"
    )

    tri = pd.DataFrame({
        "A": [100, 120, 90, 150],
        "B": [100, 110, 140, 120]
    }, index=dates)

    weights = generate_weights(
        tri,
        lookback=1,
        top_k=1
    )

    assert weights.iloc[:2].isna().all().all()

    assert weights.loc[dates[2], "A"] == 1

    assert weights.loc[dates[3], "B"] == 1

def test_weight_drift_turnover():

    weights = pd.DataFrame({
        "A": [0.5, 0.5],
        "B": [0.5, 0.5]
    })

    returns = pd.DataFrame({
        "A": [0.20, 0.0],
        "B": [0.0, 0.0]
    })

    traded = calculate_traded_fraction(
        weights,
        returns
    )

    assert traded.iloc[0] == pytest.approx(1.0)

    assert traded.iloc[1] == pytest.approx(
        0.0909090909
    )

def test_complete_rotation():

    weights = pd.DataFrame({
        "A": [1.0, 0.0],
        "B": [0.0, 1.0]
    })

    returns = pd.DataFrame({
        "A": [0.0, 0.0],
        "B": [0.0, 0.0]
    })

    traded = calculate_traded_fraction(
        weights,
        returns
    )

    assert traded.iloc[0] == pytest.approx(1.0)

    assert traded.iloc[1] == pytest.approx(2.0)

def test_backtest_transaction_costs():

    dates = pd.date_range(
        "2020-01-31",
        periods=4,
        freq="ME"
    )

    tri = pd.DataFrame({
        "A": [100, 120, 90, 150],
        "B": [100, 110, 140, 120]
    }, index=dates)

    returns = pd.DataFrame({
        "A": [0.10, -0.02],
        "B": [-0.05, 0.20]
    }, index=dates[2:])

    result = backtest_strategy(
        tri,
        returns,
        lookback=1,
        top_k=1,
        dates=dates[2:],
        cost_bps=10
    )

    expected = [
        (1 - 0.001) * 1.10 - 1,
        (1 - 0.002) * 1.20 - 1
    ]

    np.testing.assert_allclose(
        result.to_numpy(),
        expected
    )

