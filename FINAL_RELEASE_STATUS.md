# QUANT EDGE 1.0 — FINAL RELEASE STATUS: READY FOR SUBMISSION

========================================================================================
STATUS: READY FOR IMMEDIATE SUBMISSION
COMPETITION: Quant Edge 1.0 | Round 1 — Initial Screening Challenge
CHALLENGE: Risk Across Tails and Timescales
TEAM NAME: Trivia Titans
UNIVERSITY: University of Ruhuna
TRACKING CODE: SAIFA-2026-9959521B
DEADLINE: 7 October 2026, 23:59 Sri Lanka Time
TIMESTAMP: 2026-10-07T10:55:00+05:30
========================================================================================

## 1. Official Compliance & Verification Summary

| Verification Dimension | Competition Requirement | Hardened Deliverable Status | Compliance Verdict |
| :--- | :--- | :--- | :---: |
| **Team Identity** | Trivia Titans (University of Ruhuna) | Embedded across all documents, headers, and code | **100% PASS** |
| **Tracking Code** | SAIFA-2026-9959521B | Integrated across headers, PDF, and artifacts | **100% PASS** |
| **Official Metadata Check** | Registration records preserved; zero invented info | Exact official competition metadata used throughout | **100% PASS** |
| **Report Format** | PDF format | `Quant_Edge_1.0_Trivia_Titans_Final_Report.pdf` | **100% PASS** |
| **Total Physical Pages** | All pages accounted for | Exactly 8 physical pages | **100% PASS** |
| **Main Content Pages** | $\le 10$ pages (Cover & References excluded) | Exactly 6 Content Pages (Pages 2–7 $\le 10$) | **100% PASS** |
| **Cover Page** | Standalone cover page (excluded from limit) | Page 1 is an unnumbered Cover Page | **100% PASS** |
| **References & AI Page** | Standalone references page (excluded from limit) | Page 8 contains References & Metadata | **100% PASS** |
| **PDF Visual QA** | No clipped text, tables, equations, or blank pages | All 8 pages rendered and visually inspected | **100% PASS** |
| **Local-Path Audit** | Zero local machine links (file URL schemes, absolute user paths) | 100% portable relative links across all files | **100% PASS** |
| **Single Reproduction** | 1 command reproduces all numbers & figures | `python main.py` executes full pipeline | **100% PASS** |
| **Unit Test Suite** | Deterministic automated test battery | 46 of 46 tests passing (`pytest tests/ -v`) | **100% PASS** |
| **Number Audit** | All reported figures match generated CSVs | 71 of 71 parameters match (**100.0% Match, 0 Mismatches**) | **100% PASS** |
| **Hostile Reviewer Defense** | Comprehensive CFA/Quant defense | 20 of 20 hostile questions answered in detail | **100% PASS** |
| **AI Disclosure Check** | Transparent AI use statement | Back Page (Page 8) + `AI_DISCLOSURE.md` | **100% PASS** |
| **Release Archive Size** | Single ZIP archive $\le 25$ MB | `Quant_Edge_1.0_Trivia_Titans_Final.zip` (12.46 MB $\le$ 25 MB) | **100% PASS** |

---

## 2. Final Release Artifacts & File Paths

### A. Primary Submission Deliverables
- **Final Hardened PDF Report:**  
  `report/Quant_Edge_1.0_Trivia_Titans_Final_Report.pdf`
- **Interactive HTML Report:**  
  `report/Quant_Edge_1.0_Trivia_Titans_Final_Report.html`
- **Markdown Source Report:**  
  `FINAL_REPORT.md`
- **Final Packaged Submission Archive:**  
  `Quant_Edge_1.0_Trivia_Titans_Final.zip` (12.46 MB, 13,062,417 bytes, SHA-256: `73a1219022ed6c75ee81848222eb3670bab6426062d4a63a93176eb6a273d3d3`)
- **Google Drive Upload Directory:**  
  `Quant_Edge_1.0_Trivia_Titans_Final/`

### B. Exhaustive Quality Assurance Dossiers
1. `FINAL_REPORT_AUDIT.md`: Complete 24-dimension (A–X) audit with resolved issues.
2. `FINAL_NUMBER_AUDIT.csv`: 71-row itemized audit verifying every statistic with 100% precision.
3. `FINAL_HOSTILE_JUDGE_AUDIT.md`: 20 hostile questions answered in econometric depth.
4. `FINAL_SUBMISSION_CHECKLIST.md`: 30-item competition checklist with 100% PASS rating.
5. `AI_DISCLOSURE.md`: Official competition AI disclosure and ethical compliance attestation.

---

## 3. Core Scientific Findings & Boardroom Takeaway

### Core Research Question Addressed:
*"Does tail dependence change with the investment horizon, and what does ignoring this do to a portfolio's measured risk?"*

1. **Multiscale Dependence Surge:** Causal Haar wavelet decomposition confirms cross-asset correlation surges from $\bar{r} = 0.216$ at 2 days to $\bar{r} = 0.535$ at $>32$ days ($+147.8\%$), progressively eroding diversification.
2. **Horizon-Expanding Tail Concordance:** Lower-tail concordance is confirmed across short and intermediate horizons ($h \in \{1, 4, 16\}$ days, $p < 0.001$), while the 32-day horizon ($N = 70$) shows elevated point estimates but is statistically inconclusive under conservative Holm-Bonferroni control.
3. **Catastrophic Failure of the $\sqrt{h}$ Scaling Rule:** Conventional square-root-of-time scaling underestimates multi-day Expected Shortfall by **$20.80\%$ at 5 days**, **$32.40\%$ at 10 days**, and **$34.64\%$ at 20 days** under the Student-$t$ copula ($R_3$), and by **$24.16\%$ at 20 days** under empirical historical simulation ($B_0$).
4. **Out-of-Sample Model Ranking:** Over 1,262 expanding-window sessions (2021–2026), **Historical Simulation ($B_0$) achieved the superior 1-day unconditional calibration** ($S_{FZ} = -3.1810$). Among parametric copula models, **the Student-$t$ copula ($R_3$) provides better joint VaR/ES scoring than the Gaussian copula ($R_2$)** at both evaluated confidence levels ($-3.0528$ vs $-3.0308$ at 97.5%; $-2.5987$ vs $-2.5610$ at 99.0%), reducing 99.0% exceedances from 28 to 23.
5. **Regime-Conditioned Tail Buffer:** Lagged 21-day realized volatility ($\sigma_{m, t-1}^{(21)}$, zero lookahead) reveals that the Student-$t$ tail cushion expands from $+7.83\%$ in calm markets to $+12.68\%$ in crisis regimes (a **$3.15\times$ expansion** in absolute capital buffer).

### The Actionable Recommendation for Risk Managers:
> **"Do not scale 1-day Expected Shortfall to multi-day horizons using sqrt(h) alone. For horizons of 5–20 trading days, use directly aggregated multi-day risk estimates and apply a regime-aware Student-t copula stress check; retain Historical Simulation as the primary 1-day benchmark because it delivered the strongest OOS calibration."**

---

## 4. Single-Command Reproduction Protocol

To reproduce all calculations, econometric models, tables, figures, and artifacts from scratch:

```bash
# 1. End-to-End Pipeline Execution (Stages 1 through 18)
python main.py

# 2. Automated Test Battery (46 unit tests)
pytest tests/ -v

# 3. Compile Hardened Report PDF (8 pages total, 6 body pages)
python scripts/build_hardened_report.py

# 4. Verify Number Audit (100.0% match)
python scripts/verify_and_generate_number_audit.py

# 5. Build Final Release ZIP Archive (<= 25 MB)
python scripts/package_release.py
```

---
**AUTHORIZATION:** Trivia Titans Lead Quantitative Research Team  
**STATUS:** RELEASE CANDIDATE 1 — FROZEN & SUBMITTED
