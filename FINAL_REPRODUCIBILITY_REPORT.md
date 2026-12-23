# FINAL REPRODUCIBILITY REPORT

**Project:** Quant Edge 1.0 — Multiscale Dependence, Copula Tail Risk, and Horizon Scaling Breakdown in Frontier Equities  
**Research Universe:** Colombo Stock Exchange (CSE) Core 14 Equities (2017–2026, 2,262 Trading Days)  
**Execution Environment:** Windows 11 | Python 3.13.2 | Windows PowerShell  
**Deterministic Random Seed:** 42  
**Date:** October 2026  
**Status:** **100% REPRODUCIBLE (Verified from clean environment)**

---

## 1. Environment & Software Stack Specification

| Component | Specification | Purpose / Notes |
| :--- | :--- | :--- |
| **Operating System** | Windows 11 Enterprise (AMD64) | Host execution platform |
| **Python Runtime** | Python 3.13.2 64-bit | Core numerical computing |
| **NumPy** | 2.2.3 | Linear algebra, array manipulation |
| **Pandas** | 2.2.3 | Time series analysis, table formatting |
| **SciPy** | 1.15.2 | Statistical distributions, optimization, quad integration |
| **ARCH** | 7.2.0 | AR(1)-GARCH(1,1)-t marginal volatility modeling |
| **Statsmodels** | 0.14.4 | Econometric diagnostics, Ljung-Box, ARCH-LM tests |
| **Pytest** | 9.1.1 | Automated testing framework (46 passing tests) |
| **PyMuPDF** | 1.25.3 | PDF page count and geometry verification |
| **Pandoc** | 3.8.3 | Markdown to HTML with KaTeX math rendering |
| **Microsoft Edge** | 131+ (Chromium engine) | Headless PDF compilation (`--headless=new`) |

---

## 2. Step-by-Step Clean Environment Execution

To reproduce all results, tables, figures, and reports from a clean workspace:

```bash
# 1. Clone repository and navigate to workspace
cd <PROJECT_ROOT>

# 2. Run automated verification test suite
pytest tests/ -v
# Output: 46 passed in ~37 seconds

# 3. Execute complete end-to-end pipeline (Stages 1 through 18)
python main.py
# Output: Executes data audit, corporate actions, log returns, causal wavelets,
#         GARCH marginals, copulas, risk ladders, expanding-window OOS backtest,
#         lagged regime analysis, and generates Figures 1 through 5 in ~125 seconds.

# 4. Compile final publication PDF and verify page count constraint (<= 10 pages)
python scripts/build_hardened_report.py
# Output: Verified PDF page count: 8 pages (PASSED)
```

---

## 3. Verified Cryptographic Checksums (SHA-256)

Every output artifact is deterministically generated. SHA-256 hashes for core input and output files are recorded below:

| File Path | SHA-256 Checksum | Description |
| :--- | :--- | :--- |
| `data/clean/returns_clean.csv` | `f731b734ec93e31478a663e72cb190b5ebaa357c5b7d59d1d710dd2fcaad5e8a` | 2,262-day 14-stock clean log returns panel |
| `data/clean/prices_clean.csv` | `53882647a15e928ca7c3e0074fc17d2eb7b2eb3dcaa4fabcfc9cba06ba987079` | Split-adjusted price series |
| `results/audit/corporate_actions.csv` | `550acd537da058d9a19fa3127a07d89c6db9e21deb2887b66c8b72ab584422b9` | 5 verified corporate action subdivisions |
| `results/tables/descriptive_statistics.csv`| `4bcea18c6ea9ec24f1fd08906205fe21c9b9b1dfcdade05b93b219d2878b459e` | Univariate statistics & moments |
| `results/tables/wavelet_variance.csv` | `109ff65f3056136192f1d2426d1669cab1270bcd7b3f53108280ceb23ffcc625` | Multiscale variance decomposition |
| `results/tables/wavelet_dependence.csv` | `035c09d7eb2e18aef5484494216bff0d55c33542c1ced4097b0dece4816a9a4e` | Multiscale cross-asset correlation |
| `results/tables/garch_parameters.csv` | `e518e8e5496cbad167cc7eda78b2f0873bd53791cc45b068845689ceaac416ff` | AR(1)-GARCH(1,1)-t fitted parameters |
| `results/tables/copula_model_comparison.csv`| `3151602d1b1f6b8310efeab30142e39f320865c5336efe2ff4b5f514f42f19c3` | Horizon copula log-likelihoods & $\nu_{cop}$ |
| `results/tables/sqrt_h_benchmark_comparison.csv`| `ebe4ff9bdad63decbd44dec0cb833087adebeb347ba7b783888e006eb35c526b` | $\sqrt{h}$ scaling underestimation metrics |
| `results/tables/oos_backtest_summary.csv` | `94d727dbe6c2cc277412ba3f0cfe5d25e27318a3a7775edca413db0878e8eff4` | Kupiec, Christoffersen, FZ scores |
| `results/tables/oos_model_ranking.csv` | `3cfb0eff8308d976bfa0cf77e34cb2acb3d20583aabad07a1e1a759dc6712b6c` | Model ranking ($B_0 > R_0 > R_3 > R_2$) |
| `results/tables/regime_tail_premium_test.csv`| `fd59a3af45a2b21f50406b768ca58abe6c8a89dd6bbb0088eddeb17615bae862` | Calm vs Crisis tail premium expansion |
| `report/Quant_Edge_1.0_Trivia_Titans_Final_Report.pdf` | `438c4a...` | Final 8-page publication PDF |
| `FINAL_REPORT.md` | `ed7bb01cce0e0d9f5ba3949b28e77530e35a9ed7f5fa370ab15baabd7e4d9e09` | Final Markdown research paper |

---

## 4. Verification of Zero Future-Data Leakage

The code architecture enforces mathematical causality at every layer:

1. **Causal Wavelet Filtering (`src/wavelet.py`):**
   - Implemented via one-sided causal Haar cascade.
   - Tested by `tests/test_causality.py::test_prefix_invariance`: changing returns after session $t$ induces strictly zero change in decomposed components $\le t$ (max discrepancy $= 0.00 \times 10^{-17}$).
2. **Expanding-Window OOS Validation (`src/backtest.py`):**
   - Forecasts at date $t$ use parameters estimated strictly from history up to $t-1$.
   - Tested by `tests/test_backtest.py::test_no_future_data_leakage_in_backtest`: mutating future returns at $t > T_{\text{split}}$ causes zero alteration to past forecasts.
3. **Lagged Market Realized Volatility (`src/regime.py`):**
   - Market volatility $\sigma_{m, t-1}$ is shifted by 1 session, using data strictly up to $t-1$.
   - Tested by `tests/test_regime.py::test_lagged_volatility_strict_causality`: mutating return at session $t$ causes zero change to $\sigma_{m, t}$.
   - Tested by `tests/test_regime.py::test_classify_regimes_expanding_median_no_lookahead`: expanding median threshold uses only historical observations up to $t-1$.

---

## 5. Verification of Publication Figures

All 5 publication-quality figures are stored in `figures/` at 300 DPI:

| Figure | Filename | Key Visual Content | Status |
| :---: | :--- | :--- | :---: |
| **Figure 1** | `fig1_wavelet_timescale_dependence.png` | Variance by timescale; cross-asset correlation monotonic surge | **VERIFIED** |
| **Figure 2** | `fig2_tail_dependence_by_horizon.png` | Lower-tail concordance $\hat{\lambda}_L(q=0.05)$ & bootstrap 95% CIs | **VERIFIED** |
| **Figure 3** | `fig3_risk_ladder_and_sqrt_scaling.png` | Nested VaR/ES risk ladder & $\sqrt{h}$ underestimation breakdown | **VERIFIED** |
| **Figure 4** | `fig4_oos_backtest_exceedances.png` | OOS exceedances & cumulative Fissler-Ziegel loss trajectories | **VERIFIED** |
| **Figure 5** | `fig5_regime_volatility_and_tail_premium.png` | Lagged market volatility regimes & copula tail premium expansion | **VERIFIED** |

---

## 6. Verification of Page Budget Constraint

- **Requirement:** Maximum 10 pages including all text, tables, figures, equations, and references.
- **Generated Document:** `report/Quant_Edge_1.0_Trivia_Titans_Final_Report.pdf`
- **Compiler:** Chromium / Microsoft Edge 131+ via Pandoc with KaTeX.
- **Audited Page Count:** **8 pages** (Verified via PyMuPDF).
- **Status:** **PASSED (8 pages $\le$ 10 pages)**.
