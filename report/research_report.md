# Cross-Sectional Momentum in Indian Equity Markets

### A Quantitative Study of Systematic Sector Rotation

**Author:** Nishit Suresh Kumawat  
**Institution:** NIT Hamirpur  
**Project:** QuantLab-Lite

## 1. Abstract

This study investigates the effectiveness of cross-sectional
momentum strategies across Indian equity sectors using
historical Total Return Index (TRI) data spanning 2010–2026.

The research evaluates monthly sector rotation against the
NIFTY 50 and an equal-weight sector portfolio, incorporating
delayed execution, portfolio turnover, transaction costs,
parameter sensitivity and chronological validation.

The original momentum strategy outperformed the NIFTY 50
over the full backtest period but underperformed the
equal-weight benchmark. Parameter selection improved
momentum performance relative to the original configuration,
although its research-period advantage did not persist
during validation.

## 2. Research Objective

The primary research question is:

Can a systematic sector momentum strategy outperform the
NIFTY 50 and an equal-weight sector portfolio after
accounting for risk and transaction costs?

## 3. Data

Historical daily TRI data was acquired directly from the
official NIFTY Indices website through automated HTTP
requests.

- Start date: 4 January 2010
- End date: 1 October 2026
- Total observations: 24,936
- Observations per index: 4,156

The dataset includes NIFTY 50, NIFTY AUTO, NIFTY BANK,
NIFTY IT, NIFTY FMCG and NIFTY PHARMA.

Data was cleaned, standardized, validated and stored in
Parquet format for reproducible analysis.

## 4. Exploratory Risk-Return Analysis

| Index | CAGR | Volatility | Maximum Drawdown | Sharpe |
|---|---:|---:|---:|---:|
| NIFTY AUTO | 14.54% | 21.07% | -61.06% | 0.760 |
| NIFTY PHARMA | 13.13% | 17.94% | -51.96% | 0.788 |
| NIFTY FMCG | 12.99% | 16.31% | -31.99% | 0.842 |
| NIFTY BANK | 12.14% | 22.57% | -47.85% | 0.629 |
| NIFTY IT | 11.91% | 21.34% | -42.00% | 0.642 |
| NIFTY 50 | 10.41% | 16.35% | -38.27% | 0.697 |

NIFTY AUTO generated the highest compounded return,
while NIFTY FMCG achieved the highest risk-adjusted
performance under a zero risk-free rate assumption.

Correlation analysis also revealed meaningful differences
in sector return behaviour.

## 5. Strategy Methodology

The original strategy uses cross-sectional momentum
to rank five sector indices based on their previous
six-month TRI returns.

Strategy specifications:

- Lookback period: 6 months
- Selected sectors: Top 2
- Portfolio weighting: Equal weight
- Rebalancing frequency: Monthly
- Short selling: None
- Execution: First trading day's close of the following month

Portfolio weights are shifted forward to prevent
look-ahead bias.

## 6. Portfolio Backtesting

Three portfolios were evaluated:

1. Cross-sectional momentum portfolio
2. Equal-weight sector portfolio
3. NIFTY 50 benchmark

The full backtest covers 194 monthly holding periods,
labelled August 2010 to September 2026.

### Gross Results with Delayed Execution

| Portfolio | Gross CAGR |
|---|---:|
| Momentum | 12.007% |
| Equal Weight | 13.854% |
| NIFTY 50 | 10.490% |

The momentum portfolio outperformed the market benchmark
but failed to outperform the equal-weight sector portfolio.

## 7. Transaction Costs and Turnover

Portfolio turnover was calculated using differences
between drifted portfolio weights and subsequent target
allocations.

| Portfolio | Average Monthly One-Way Turnover |
|---|---:|
| Momentum | 26.571% |
| Equal Weight | 1.588% |
| NIFTY 50 | 0.000% |

An illustrative transaction cost of 10 basis points
per amount traded was applied to purchases and sales.

### Net Backtest Results

| Portfolio | CAGR | Volatility | Max Drawdown | Sharpe |
|---|---:|---:|---:|---:|
| Momentum | 11.291% | 17.535% | -40.242% | 0.701 |
| Equal Weight | 13.804% | 14.913% | -31.786% | 0.947 |
| NIFTY 50 | 10.483% | 16.654% | -32.026% | 0.686 |

Transaction costs reduced momentum CAGR by 0.716
percentage points, compared with 0.050 percentage
points for the equal-weight portfolio.

## 8. Transaction Cost Sensitivity

| Cost (bps) | Momentum CAGR | Equal Weight CAGR | NIFTY 50 CAGR |
|---:|---:|---:|---:|
| 0 | 12.007% | 13.854% | 10.490% |
| 5 | 11.648% | 13.829% | 10.486% |
| 10 | 11.291% | 13.804% | 10.483% |
| 20 | 10.579% | 13.753% | 10.476% |
| 25 | 10.225% | 13.728% | 10.472% |
| 50 | 8.467% | 13.603% | 10.455% |
| 100 | 5.020% | 13.352% | 10.421% |

The estimated break-even transaction cost relative
to NIFTY 50 was approximately 21.47 basis points,
based on linear interpolation.

## 9. Parameter Sensitivity Analysis

Fifteen configurations were evaluated using momentum
lookback periods of 3, 6 and 12 months and portfolio
sizes ranging from one to five sectors.

Parameters were selected using the research period
of February 2011 to December 2018.

### Research-Period Sharpe Ratios

| Lookback | Top 1 | Top 2 | Top 3 | Top 4 | Top 5 |
|---|---:|---:|---:|---:|---:|
| 3 months | 0.169 | 0.718 | 0.767 | 0.984 | 1.171 |
| 6 months | 0.545 | 0.912 | 1.146 | 1.317 | 1.171 |
| 12 months | 1.059 | 1.142 | 1.133 | 1.146 | 1.171 |

The configuration with six-month momentum and four
selected sectors achieved the highest research-period
Sharpe ratio of 1.317.

## 10. Chronological Validation

The selected configuration was evaluated without further
parameter tuning over February 2019 to September 2026.

| Portfolio | CAGR | Volatility | Max Drawdown | Sharpe |
|---|---:|---:|---:|---:|
| Selected Momentum | 10.633% | 17.565% | -33.066% | 0.668 |
| Original Momentum | 8.961% | 19.465% | -39.230% | 0.541 |
| Equal Weight | 13.118% | 16.676% | -27.718% | 0.828 |
| NIFTY 50 | 11.184% | 17.639% | -32.026% | 0.695 |

Although parameter selection improved performance
relative to the original momentum strategy, the
selected strategy underperformed both benchmarks
during validation.

## 11. Limitations

- Index-level returns do not directly represent
  achievable returns from investable instruments.
- Transaction costs are hypothetical and simplified.
- Final liquidation costs and instrument-specific
  expenses are excluded.
- Monthly drawdowns may underestimate intramonth losses.
- Sharpe ratios assume a zero risk-free rate.
- The sector universe contains only five sectors.
- Validation is retrospective and is not a completely
  untouched prospective experiment.

## 12. Conclusion

The research found that cross-sectional sector momentum
did not consistently outperform a diversified equal-weight
sector portfolio over the investigated period.

Transaction costs and portfolio turnover substantially
reduced momentum performance. Furthermore, the
research-period advantage of the selected configuration
did not persist during subsequent validation.

These results highlight the importance of appropriate
benchmarks, realistic execution assumptions, transaction
cost modelling and chronological validation when
evaluating systematic investment strategies.


![Historical index performance](figures/growth_of_one.png)
![Correlation Heatmap](figures/correlation_heatmap.png)
![Risk Return](figures/risk_return.png)
![Portfolio Performance](figures/portfolio_performance.png)
![Transaction cost sensitivity](figures/transaction_cost_sensitivity.png)
![Validation performance](figures/validation_performance.png)
