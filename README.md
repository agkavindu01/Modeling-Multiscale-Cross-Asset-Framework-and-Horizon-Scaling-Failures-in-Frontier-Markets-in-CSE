# Modeling-Multiscale-Cross-Asset-Framework-and-Horizon-Scaling-Failures-in-Frontier-Markets-in-CSE
Built a quantitative risk modeling framework in Python analyzing multiscale cross-asset dependence and $\sqrt{h}$ Expected Shortfall scaling failures across 14 Colombo Stock Exchange equities (2017–2026). Combined causal Haar wavelets, AR(1)-GARCH(1,1)-t marginals, Student-t copulas, and expanding window out of sample backtesting.
# Modeling Multiscale Cross-Asset Framework Based on Copula Dynamics and Horizon Scaling Failures in Frontier Markets in CSE

**An Empirical Investigation of the Colombo Stock Exchange (2017–2026)**

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](requirements.txt)
[![Tests](https://img.shields.io/badge/pytest-46%20passed-2EA043)](tests/)
[![Report](https://img.shields.io/badge/Final%20Report-PDF-B31B1B)](final_report.pdf)

## Overview

This repository contains the data, econometric pipeline, verification tests, empirical outputs, and final research report investigating whether tail dependence changes across investment horizons in the Colombo Stock Exchange (CSE) and how ignoring this distorts multi-day portfolio risk.

- **Authors:** Induwara U.G.N., Dilshan A.M.B., Gayashan A.G.K., Jayamaha J.M.D.R.L., Madhusanka P.A.P.
- **Team:** Trivia Titans, University of Ruhuna — *Quant Edge 1.0 (SAIFA-2026-9959521B)*
- **Dataset:** 14 pre-specified CSE equities across 6 sectors (`CARG`, `CFIN`, `COMB`, `DIAL`, `HAYL`, `HHL`, `HNB`, `JKH`, `LOLC`, `MELS`, `NDB`, `SAMP`, `SLTL`, `VONE`), spanning **2,262 common trading sessions** (2 Jan 2017 – 28 Aug 2026), split-adjusted for verified corporate actions.

## Key Findings

- **Multiscale Dependence Surge:** Mean cross-asset Pearson correlation rises from **0.2158** (2-day) to **0.5348** (>32-day), a **+147.8%** increase.
- **Excess Lower-Tail Concordance:** Statistically significant excess lower-tail dependence over the Gaussian benchmark at 1, 4, and 16 days (Holm-adj. $p < 0.001$); inconclusive at 32 days ($N = 70$, $p = 0.120$).
- **Failure of $\sqrt{h}$ Scaling:** Scaling 1-day $\text{ES}_{97.5\%}$ by $\sqrt{h}$ underestimates multi-day risk by **20.80%** (5d), **32.40%** (10d), and **34.64%** (20d) under the Student-$t$ copula ($R_3$), and up to **24.16%** (20d) under Historical Simulation ($B_0$).
- **Out-of-Sample Calibration (2021–2026, 1,262 days):** Historical Simulation ($B_0$) ranks #1 at 1-day calibration (FZ `-3.1810`), while the Student-$t$ copula ($R_3$, FZ `-3.0528`) outperforms the Gaussian copula ($R_2$, FZ `-3.0308`), which fails 99% coverage ($p = 0.0002$).
- **Crisis Regime Buffer:** Under strictly lagged 21-day volatility regimes, the Student-$t$ tail premium expands from **+7.83% to +12.68%** at 97.5% (**3.15×** absolute cushion) and **+14.25% to +20.47%** at 99.0% (**2.82×**).

> **Practical Recommendation:** Retain Historical Simulation for 1-day reporting, compute 5–20 day reserves from directly aggregated multi-day returns (rather than $\sqrt{h}$ scaling), and apply a regime-aware Student-$t$ copula stress buffer (+12% to +20%) during high-volatility periods.

## Quick Start

```bash
git clone <repository-url>
cd <repository-folder>
pip install -r requirements.txt

# Reproduce all tables, audits, and figures (deterministic seed = 42)
python main.py

# Fast smoke test (~15s) or run all 46 automated tests
python main.py --fast
pytest tests/ -v
```

## Project Files & Directory Guide

| Path | Description |
| :--- | :--- |
| [`final_report.pdf`](final_report.pdf) | Final publication-ready research paper (LaTeX PDF). |
| [`FINAL_REPORT.md`](FINAL_REPORT.md) | Complete Markdown version of the research report. |
| [`main.py`](main.py) | Master entry point executing the full deterministic pipeline (Stages 1–18). |
| [`config.py`](config.py) | Global settings: 14 CSE tickers, sector map, horizons, Monte Carlo draws, and seed (`42`). |
| [`requirements.txt`](requirements.txt) | Python dependencies required to run the project. |
| [`data/`](data/) | `raw/` (14 CSE daily CSVs), `clean/` (aligned & split-adjusted prices/returns), and `metadata/` (SHA-256 hashes). |
| [`src/`](src/) | Core modules: data audit (`data.py`), splits (`corporate_actions.py`), returns (`returns.py`), causal Haar wavelets (`wavelet.py`), horizons (`horizons.py`), AR-GARCH-$t$ (`marginals.py`), tail concordance (`dependence.py`), Gaussian/Student-$t$ copulas (`copula.py`), Monte Carlo risk ladder (`simulation.py`), OOS backtest (`backtest.py`), lagged regimes (`regime.py`), and plotting (`visualization.py`). |
| [`tests/`](tests/) | 12 `pytest` test modules (46 tests) verifying split integrity, wavelet causality, copula stability, and zero lookahead. |
| [`figures/`](figures/) | 5 high-resolution (300 DPI) result plots (`fig1`–`fig5`) featured in the paper. |
| [`results/`](results/) | Generated `audit/` logs, `tables/` (all empirical CSV & Markdown tables), and `logs/pipeline.log`. |
| [`scripts/`](scripts/) | Utility scripts for report compilation, PDF auditing, number verification, and release packaging. |
| [`01_Report/`](01_Report/) & [`report/`](report/) | Report build artifacts (LaTeX `.tex`, standalone HTML, CSS, and compiled PDF versions). |
| [`05_Documentation/`](05_Documentation/) | Packaged audit & compliance dossiers (also at root): [`FINAL_REPRODUCIBILITY_REPORT.md`](FINAL_REPRODUCIBILITY_REPORT.md), [`FINAL_HOSTILE_JUDGE_AUDIT.md`](FINAL_HOSTILE_JUDGE_AUDIT.md), [`FINAL_NUMBER_AUDIT.csv`](FINAL_NUMBER_AUDIT.csv), [`FINAL_REPORT_AUDIT.md`](FINAL_REPORT_AUDIT.md), [`FINAL_RELEASE_STATUS.md`](FINAL_RELEASE_STATUS.md), [`FINAL_SUBMISSION_CHECKLIST.md`](FINAL_SUBMISSION_CHECKLIST.md), and [`AI_DISCLOSURE.md`](AI_DISCLOSURE.md). |

## AI Assistance Disclosure

Generative AI tools (including Google DeepMind Antigravity) assisted with coding, debugging, and formatting. All methodological choices, interpretations, and verified deterministic outputs remain the responsibility of the research team. See [`AI_DISCLOSURE.md`](AI_DISCLOSURE.md).
```bash
# Run the full pipeline
python main.py

# Run the automated test suite (46 passed, 0 failed)
pytest tests/ -v
