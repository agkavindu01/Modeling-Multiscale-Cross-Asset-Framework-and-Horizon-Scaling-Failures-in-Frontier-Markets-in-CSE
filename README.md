# Modeling Multiscale Cross-Asset Copula Dynamics and Horizon Scaling Failures in the CSE

**Quant Edge 1.0 | Round 1: Initial Screening Challenge — *Risk Across Tails and Timescales***  
**Team:** Trivia Titans, University of Ruhuna 🏆 *Top 20 Finalist (Shortlisted from 40 University Teams)*

---

## Background

**Quant Edge 1.0** is a national quantitative research competition organized by [CFA Society Sri Lanka](https://www.linkedin.com/company/cfa-society-sri-lanka/) and [Acuity Analytics](https://www.linkedin.com/company/acuityanalytics/), in collaboration with [SAIFA – University of Colombo](https://www.linkedin.com/company/uocsaifa/). The competition challenges university teams to solve real-world risk and modeling problems using data, statistics, and code.

In **Round 1 (Initial Screening Challenge)**, teams were given an open research theme: **"Risk Across Tails and Timescales."** Our team, **Trivia Titans** from the **University of Ruhuna**, investigated this problem on the **Colombo Stock Exchange (CSE)**—a frontier equity market where textbook risk assumptions are most likely to break down.

> **Research Question:** *Does tail dependence change with the investment horizon, and what happens to risk estimates if we ignore it?*

Financial institutions routinely scale 1-day Expected Shortfall (ES) to 5-, 10-, or 20-day horizons using the square-root-of-time ($\sqrt{h}$) rule. We tested whether that shortcut holds in the CSE.

---

## 📊 What We Built

- A **14-stock CSE universe** covering **2017–2026** (2,262 common trading sessions), complete with a forensic corporate action audit and stock-split adjustments
- **Causal Haar wavelet analysis** to track cross-asset dependence across timescales without lookahead bias
- **AR(1)–GARCH(1,1)–$t$ marginals** paired with **Gaussian vs. Student-$t$ copulas** across multiple horizons
- **Expanding-window out-of-sample backtesting** (Kupiec POF + Fissler–Ziegel joint scoring) and **lagged high-volatility regime analysis**

## 🔍 What We Found

- Cross-stock correlation rises from **0.22 to 0.53** as timescales lengthen, causing diversification benefits to fade
- Lower-tail co-movement significantly exceeds Gaussian assumptions
- $\sqrt{h}$ scaling understates 20-day Expected Shortfall by **~35%**
- The **Student-$t$ copula** is the stronger parametric model, and its tail-risk cushion expands during high-volatility crisis regimes

> **💡 Key Takeaway:** For multi-day horizons, aggregate returns directly rather than relying on $\sqrt{h}$ scaling, keep **Historical Simulation** as the primary 1-day benchmark, and apply a **regime-aware Student-$t$ copula buffer** during periods of market stress.

---

## 👥 Team — Trivia Titans (University of Ruhuna)

- **Induwara U.G.N.**
- **[Bhanuka Dilshan](https://www.linkedin.com/in/bhanuka2001/)** (Dilshan A.M.B.)
- **[Kavindu Gayashan](https://www.linkedin.com/in/kavindugayashan2001/)** (Gayashan A.G.K.)
- **[Ruchira Jayamaha](https://www.linkedin.com/in/ruchira-jayamaha/)** (Jayamaha J.M.D.R.L.)
- **[Pasindu Madhushanka](https://www.linkedin.com/in/pasindu-madhushanka-71047b276/)** (Madhusanka P.A.P.)

Special thanks to the organizers of **Quant Edge 1.0** for hosting this challenge.

---

## 🚀 Quick Start

```bash
pip install -r requirements.txt
python main.py          # Reproduce all tables, audits, and figures (seed = 42)
pytest tests/ -v        # Run all 46 automated verification tests
```

---

## 📁 Repository Files & Structure

| File / Folder | What It Contains |
| :--- | :--- |
| [`final_report.pdf`](final_report.pdf) | Final publication-ready research paper (LaTeX PDF). |
| [`FINAL_REPORT.md`](FINAL_REPORT.md) | Complete Markdown version of the research report. |
| [`main.py`](main.py) | Master script that runs the entire pipeline end-to-end (`--fast`, `--audit`, `--test` supported). |
| [`config.py`](config.py) | Project settings: 14 CSE tickers, sector map, horizons, Monte Carlo draws, and random seed (`42`). |
| [`requirements.txt`](requirements.txt) | Python package dependencies required to run the code. |
| [`data/`](data/) | `raw/` (14 raw daily CSE CSVs), `clean/` (aligned & split-adjusted prices/returns), and `metadata/` (SHA-256 file hashes). |
| [`src/`](src/) | Core Python modules for data auditing, corporate actions, returns, causal wavelets, multi-horizon aggregation, GARCH marginals, tail dependence, copulas, Monte Carlo simulation, OOS backtesting, regime analysis, and plotting. |
| [`tests/`](tests/) | 12 `pytest` test files (46 tests) verifying split adjustments, wavelet causality, copula stability, and zero lookahead. |
| [`figures/`](figures/) | The 5 high-resolution (300 DPI) plots (`fig1`–`fig5`) used in the final paper. |
| [`results/`](results/) | Generated `audit/` reports, `tables/` (all empirical CSV & Markdown result tables), and `logs/pipeline.log`. |
| [`scripts/`](scripts/) | Utility scripts for compiling the report, verifying numbers against CSVs, auditing PDFs, and packaging releases. |
| [`01_Report/`](01_Report/) & [`report/`](report/) | Report source files (LaTeX `.tex`, standalone HTML, CSS, figure assets, and compiled PDF builds). |
| [`05_Documentation/`](05_Documentation/) | Packaged copies of verification & audit files (also located at root): [`FINAL_REPRODUCIBILITY_REPORT.md`](FINAL_REPRODUCIBILITY_REPORT.md), [`FINAL_HOSTILE_JUDGE_AUDIT.md`](FINAL_HOSTILE_JUDGE_AUDIT.md), [`FINAL_NUMBER_AUDIT.csv`](FINAL_NUMBER_AUDIT.csv), [`FINAL_REPORT_AUDIT.md`](FINAL_REPORT_AUDIT.md), [`FINAL_RELEASE_STATUS.md`](FINAL_RELEASE_STATUS.md), [`FINAL_SUBMISSION_CHECKLIST.md`](FINAL_SUBMISSION_CHECKLIST.md), and [`AI_DISCLOSURE.md`](AI_DISCLOSURE.md). |
