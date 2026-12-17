# QuantLab-Lite

A quantitative finance research project investigating
cross-sectional momentum and systematic sector rotation
across Indian equity markets.

## Research Objective

Evaluate whether a momentum-based sector rotation strategy
can outperform the NIFTY 50 TRI and an equal-weight sector
portfolio after accounting for risk, portfolio turnover,
transaction costs and delayed execution.

## Dataset

- Source: Official NIFTY Indices
- Frequency: Daily Total Return Index (TRI)
- Period: January 2010 – October 2026
- Observations: 24,936
- Indices: NIFTY 50, AUTO, BANK, FMCG, IT and PHARMA

## Methodology

1. Automated historical data acquisition using HTTP requests.
2. Data cleaning, standardization and validation.
3. Exploratory return and risk analysis.
4. Cross-sectional momentum signal generation.
5. Monthly portfolio construction and backtesting.
6. Delayed execution and transaction cost modelling.
7. Momentum parameter sensitivity and chronological validation.
8. SQL-based financial analysis using DuckDB.
9. Automated data and strategy testing using pytest.

## Full-Period Backtest Results

Returns incorporate delayed execution and an assumed
transaction cost of 10 basis points per amount traded.

| Portfolio | CAGR | Volatility | Max Drawdown | Sharpe |
|---|---:|---:|---:|---:|
| Momentum | 11.29% | 17.54% | -40.24% | 0.701 |
| Equal Weight | 13.80% | 14.91% | -31.79% | 0.947 |
| NIFTY 50 | 10.48% | 16.65% | -32.03% | 0.686 |

## Research Findings

The original momentum strategy outperformed the NIFTY 50
over the full backtest period but underperformed the
equal-weight sector portfolio.

Higher portfolio turnover significantly reduced momentum
returns after transaction costs.

Parameter sensitivity analysis identified six-month
momentum with four selected sectors as the strongest
research-period configuration by Sharpe ratio. However,
its advantage over the benchmarks did not persist during
the subsequent validation period.

## Technology Stack

- Python
- pandas
- NumPy
- Matplotlib
- DuckDB and SQL
- PyArrow and Parquet
- Requests
- pytest
- Jupyter
- Git and GitHub

## Project Structure

```text
quantlab-lite/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
├── tests/
├── report/
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone https://github.com/nishit-k582006/quantlab-lite.git
cd quantlab-lite
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run the notebooks in numerical order to reproduce the
data processing, analysis and backtesting.

## Testing

After generating the processed dataset:

```bash
python -m pytest -v
```

The project includes 11 automated tests covering data
integrity, momentum signal timing, portfolio weight drift,
turnover, transaction costs and performance metrics.

## Limitations

- Index-level simulation rather than actual ETF execution.
- Simplified proportional transaction costs.
- Monthly portfolio observations may miss intramonth drawdowns.
- Zero risk-free rate used for Sharpe ratio calculations.
- Retrospective chronological validation rather than a
  completely untouched prospective test.

This project is intended for quantitative research
and educational purposes.

## Author

Nishit Suresh Kumawat
B.Tech Mathematics and Scientific Computing
NIT Hamirpur