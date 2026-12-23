# QUANT EDGE 1.0 — FINAL SUBMISSION CHECKLIST (30-POINT VERIFICATION)

**Team Name:** Trivia Titans  
**Institution:** University of Ruhuna  
**Challenge Round:** Round 1 — Initial Screening Challenge  
**Research Challenge:** Risk Across Tails and Timescales  
**Official Tracking Code:** SAIFA-2026-9959521B  
**Submission Deadline:** 7 October 2026, 23:59 Sri Lanka Time  
**Final Verdict:** **100% READY FOR SUBMISSION (30 / 30 PASS)**

---

| Item # | Verification Category | Competition Requirement / Audit Criteria | Implementation Status | Verdict |
| :---: | :--- | :--- | :--- | :---: |
| **1** | **Identity** | Team Name is "Trivia Titans" | Confirmed across all headers and artifacts | **PASS** |
| **2** | **Identity** | Institution is "University of Ruhuna" | Confirmed across all headers and artifacts | **PASS** |
| **3** | **Identity** | Tracking code is "SAIFA-2026-9959521B" | Confirmed across all documents and metadata | **PASS** |
| **4** | **Deadline** | Meets submission deadline (7 Oct 2026, 23:59) | Release frozen and packaged on 7 Oct 2026 | **PASS** |
| **5** | **Research Core** | Explicitly answers core research question | Answered in Title, Abstract, Section 1, and Box 7 | **PASS** |
| **6** | **Report Format** | Report provided as high-quality PDF | `Quant_Edge_1.0_Trivia_Titans_Final_Report.pdf` | **PASS** |
| **7** | **Page Limit** | Main report $\le 10$ pages including figures & tables | Main body is 6 pages (Pages 2–7) | **PASS** |
| **8** | **Cover Exclusion** | Standalone cover page excluded from limit | Page 1 is an unnumbered Cover Page | **PASS** |
| **9** | **Ref Exclusion** | References section excluded from limit | Page 8 contains References & Metadata | **PASS** |
| **10** | **AI Disclosure** | Mandatory AI assistance disclosure included | Included in PDF Page 8 & `AI_DISCLOSURE.md` | **PASS** |
| **11** | **Asset Universe** | All 14 CSE equities retained as universe | All 14 stocks analyzed across all stages | **PASS** |
| **12** | **Data Integrity** | Zero ETF substitution or synthetic data | Real CSE data only; verified against exchange | **PASS** |
| **13** | **Stock Splits** | Verified adjustment for 5 structural splits | CFIN, HAYL, SAMP, JKH, HHL adjusted | **PASS** |
| **14** | **Corporate Actions**| Transparent cash dividend documentation | Documented as split-adjusted price series | **PASS** |
| **15** | **Wavelets** | Causal Haar multiscale decomposition | Zero lookahead; causal backward filters | **PASS** |
| **16** | **Marginals** | AR(1)-GARCH(1,1)-$t$ marginal models | Two-stage IFM estimation for all 14 assets | **PASS** |
| **17** | **DoF Separation** | Distinct innovation $\nu$ vs copula $\nu_{\text{cop}}$ | Explicitly distinguished in text & equations | **PASS** |
| **18** | **Copula Models** | Multivariate Gaussian vs Student-$t$ copulas | Calibrated across $h \in \{1, 5, 10, 20\}$ days | **PASS** |
| **19** | **Matrix Stability**| 14D Kendall tau positive-definiteness verified | Min eigenvalue = 0.476, Cond No = 9.57 (all horizons >= 0.101) | **PASS** |
| **20** | **Risk Ladder** | Nested risk ladder evaluated (B0, R0, R1, R2, R3) | VaR & ES at 97.5% and 99.0% computed | **PASS** |
| **21** | **Scaling Rule** | Failure of conventional $\sqrt{h}$ scaling proved | 20.80% to 34.64% underestimation demonstrated | **PASS** |
| **22** | **OOS Design** | Genuine expanding-window (2021–2026, 1,262 days)| Initial 1,000d burn-in; quarterly refits | **PASS** |
| **23** | **OOS Battery** | Kupiec POF, Christoffersen, Fissler-Ziegel tests | Complete battery with exact $p$-values | **PASS** |
| **24** | **Honest Ranking** | Historical Sim #1 overall; Student-$t$ #1 copula | Strictly evidence-based; no exaggerated claims | **PASS** |
| **25** | **Regime Analysis**| Non-anticipative lagged volatility $\sigma_{m,t-1}^{(21)}$ | Uses data strictly up to $t-1$; zero lookahead | **PASS** |
| **26** | **Regime Nuance** | Characterized as empirical association, not cause | Causal vs associational nuance emphasized | **PASS** |
| **27** | **Actionable Box** | Single actionable recommendation for risk managers | Featured callout box in Section 7 | **PASS** |
| **28** | **Reproducibility**| Single-command execution: `python main.py` | Runs full pipeline end-to-end | **PASS** |
| **29** | **Unit Test Suite**| Automated unit test suite passing 100% | 46 of 46 unit tests passing (`pytest`) | **PASS** |
| **30** | **Package Archive**| Final ZIP file size $\le 25$ MB | Clean archive assembled (12.46 MB <= 25 MB) | **PASS** |

---

## Final Certification

The submission package has passed all thirty formal competition and scientific quality checks. The code, report, figures, tables, and documentation are hardened, verified, and ready for immediate evaluation by the Quant Edge 1.0 judging panel.
