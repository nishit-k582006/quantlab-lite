import pandas as pd
import numpy as np

def calculate_performance(returns):

    wealth = (1 + returns).cumprod()

    years = len(returns) / 12

    total_return = wealth.iloc[-1] - 1

    cagr = wealth.iloc[-1] ** (1 / years) - 1

    volatility = returns.std() * np.sqrt(12)

    sharpe = (returns.mean() * 12) / volatility

    initial_wealth = pd.DataFrame(
        1.0,
        index=[0],
        columns=returns.columns
    )

    wealth = pd.concat(
        [initial_wealth, wealth],
        ignore_index=True
    )

    drawdown = wealth / wealth.cummax() - 1

    max_drawdown = drawdown.min()

    return pd.DataFrame({
        "Total Return (%)": total_return * 100,
        "CAGR (%)": cagr * 100,
        "Volatility (%)": volatility * 100,
        "Max Drawdown (%)": max_drawdown * 100,
        "Sharpe (0 RF)": sharpe
    })


