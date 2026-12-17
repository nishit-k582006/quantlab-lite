import pandas as pd
import pytest

from src.metrics import calculate_performance


def test_total_return_and_drawdown():

    returns = pd.DataFrame({
        "Portfolio": [-0.10, 0.20]
    })

    metrics = calculate_performance(returns)

    assert metrics.loc[
        "Portfolio", "Total Return (%)"
    ] == pytest.approx(8.0)

    assert metrics.loc[
        "Portfolio", "Max Drawdown (%)"
    ] == pytest.approx(-10.0)