# FINAL REPORT PRE-RELEASE AUDIT (STEP 1)

**Project:** Quant Edge 1.0 — Initial Screening Challenge  
**Team Name:** Trivia Titans  
**University:** University of Ruhuna  
**Tracking Code:** SAIFA-2026-9959521B  
**Auditor:** Quantitative Risk QA & Hostile-Reviewer Audit System  
**Audit Date:** 7 October 2026  
**Audit Target:** Current Report Draft (`report/Quant_Edge_1.0_Final_Report.pdf` and `FINAL_REPORT.md`)

---

## 1. Audit Scope & Methodology

This audit evaluates the pre-existing draft against all 24 dimensions specified in the competition guidelines, checking both text extractions and rendered visual page images. Every identified item is categorized by severity:
- **CRITICAL:** Regulatory/competition non-compliance, factual overclaim, or ranking inversion.
- **HIGH:** Scientific nuance omission, missing challenge requirements, or terminology overstatement.
- **MEDIUM:** Editorial imprecision, missing standard metadata labels, or structural refinement needed.
- **LOW:** Minor typographical or formatting polish.

---

## 2. Comprehensive Findings Matrix (Dimensions A through X)

| Dimension | Topic | Identified Finding / Issue | Severity | Action Required in Hardened Release |
| :--- | :--- | :--- | :---: | :--- |
| **A** | **Cover / Identity** | Official team name ("Trivia Titans"), university ("University of Ruhuna"), and tracking code ("SAIFA-2026-9959521B") were not explicitly identified on a standalone cover page. | **CRITICAL** | Create a standalone Cover Page containing complete competition metadata. |
| **B** | **Page Count** | Current PDF is 8 total pages without a distinct cover page. Competition rules specify: *Maximum 10 pages INCLUDING figures and tables. Cover page and references are excluded.* | **HIGH** | Format the paper into: (1) Cover Page [excluded], (2) Main Report Body [8–9 pages $\le$ 10 pages], (3) References & AI Disclosure [excluded]. |
| **C** | **Research Question** | The exact official challenge question: *"Does tail dependence change with the investment horizon, and what does ignoring this do to a portfolio's measured risk?"* was paraphrased rather than prominently headlined. | **HIGH** | Headline the exact official challenge question prominently in Section 1 and in the Abstract, supported by the 5 operational research questions. |
| **D** | **CSE Universe** | Current draft described the 14 equities as "14 liquid, dominant equities", inadvertently implying that a formal liquidity optimization or screening filter was conducted. | **HIGH** | Replace with: *"14 pre-specified CSE equities selected to provide sector-diversified exposure across banking, diversified financials, conglomerates, consumer staples, telecommunications, and capital goods."* |
| **E** | **Data Period** | Sample period (2017–2026, 2,262 trading days) is correct, but calendar boundary justifications need explicit cross-referencing to CSE market halts (2020 COVID shutdown, 2022 currency/sovereign crisis halts). | **MEDIUM** | Emphasize common trading calendar construction and market-wide halt handling. |
| **F** | **Corporate Actions** | Stock split treatment is correct, but wording must unambiguously state: *"Cash dividends and rights issues were not incorporated into the price adjustment and the analysis therefore uses split-adjusted transaction prices rather than a total-return series."* | **MEDIUM** | Clarify that series is split-adjusted transaction close rather than total-return. |
| **G** | **Wavelet Terminology** | Algorithm was described generically as "MODWT". The implementation is specifically a causal Haar cascade satisfying prefix invariance. | **MEDIUM** | Standardize terminology to: *"causal Haar multiscale decomposition (MODWT-style)"* and emphasize the distinction between wavelet timescale and investment horizon. |
| **H** | **GARCH Methodology** | Marginal degrees of freedom ($\nu_{\text{marg}} \approx 2.70 - 3.58$) and copula degrees of freedom ($\nu_{\text{cop}} \approx 7.5 - 9.5$) were reported correctly, but their distinct financial meanings must be explicitly reinforced. | **HIGH** | Explicitly define: Marginal $\nu$ governs individual asset innovation fatness; Copula $\nu$ governs cross-asset tail co-movement / synchronization. |
| **I** | **Copula Methodology** | Large likelihood ratio values were reported. While degrees of freedom are finite, testing Gaussian vs Student-$t$ involves a parameter on the boundary ($\nu \to \infty$). | **HIGH** | Avoid naive asymptotic LR $p$-values; state that large likelihood gains and stable finite $\nu_{\text{cop}}$ provide strong empirical evidence for joint heavy tails. |
| **J** | **Tail-Dependence Testing** | Excess tail concordance at 32 days has a confidence interval that crosses zero (CI: $[-0.024, 0.293]$) and is not significant under Holm-Bonferroni FWER control. | **HIGH** | Explicitly state: Significant excess lower-tail concordance is confirmed at short and intermediate horizons ($h \in \{1, 4, 16\}$), while evidence becomes inconclusive at 32 days due to reduced sample size ($N=70$). |
| **K** | **VaR/ES Risk Ladder** | Mathematical formula for Expected Shortfall must be clearly defined with consistent notation. | **LOW** | Verify integral definition of ES and uniform discrete estimator notation. |
| **L** | **$\sqrt{h}$ Scaling Analysis** | Benchmark scaling formula must be strictly verified as $\text{ES}_h^{(\sqrt{})} = \sqrt{h} \times \text{ES}_1$ and not confused with $h \times \text{ES}_1$. | **MEDIUM** | Ensure all text and table headers state $\sqrt{h} \cdot \text{ES}_1$. |
| **M** | **OOS Backtesting** | Report must unambiguously state that **Historical Simulation ($B_0$) achieved the best overall 1-day OOS calibration**, while Student-$t$ ($R_3$) was the best-performing *parametric copula*. | **CRITICAL** | Strictly enforce the approved ranking: $B_0 > R_0 > R_3 > R_2$. Never state that Student-$t$ is best overall. |
| **N** | **Regime Analysis** | Current draft contained the phrase "causes the Student-$t$ incremental safety buffer to expand", which risks being misconstrued as a causal claim. | **HIGH** | Replace with: *"The regime analysis provides evidence of a strong regime-conditional association, not a causal effect."* |
| **O** | **Actionable Recommendation** | The official challenge explicitly mandates **ONE concrete recommendation** that a risk manager could act on tomorrow. Current draft had multiple bullet points. | **CRITICAL** | Create a single, prominent, dedicated callout box labeled **Actionable Recommendation** containing the pre-specified operational guidance. |
| **P** | **Limitations** | Limitations are honest, but must clearly note discrete regime thresholds vs. continuous regime switching, and radial tail symmetry of the Student-$t$ copula. | **MEDIUM** | Expand limitations section to explicitly address these points. |
| **Q** | **Reproducibility** | Official reproduction command `python main.py` must run fully deterministically without requiring local absolute paths or external downloads. | **CRITICAL** | Verify relative paths and automated deterministic pipeline execution. |
| **R** | **AI Disclosure** | AI disclosure must be fully transparent, noting material use of generative AI (Google DeepMind Antigravity) for coding, debugging, drafting, and formatting under human pair programming. | **HIGH** | Include full standardized AI disclosure in README, report appendix, and dedicated `AI_DISCLOSURE.md`. |
| **S** | **References** | Bibliography must contain only genuinely cited academic literature with complete citations. | **MEDIUM** | Format references into standard academic journal style on an excluded final page. |
| **T** | **Figures** | All 5 figures must have crisp legends, visible percentage axes, readable labels, and descriptive captions. | **HIGH** | Inspect all figures in PDF layout to ensure zero clipping, cropping, or overlap. |
| **U** | **Tables** | Tables must follow clean academic formatting (horizontal rules, right-aligned numbers). | **MEDIUM** | Ensure Table 1 through Table 8 have clean typography and zero text wrap distortion. |
| **V** | **Equations** | Mathematical equations must be rendered crisply without missing superscripts or broken KaTeX symbols. | **HIGH** | Audit KaTeX rendering in headless Chromium PDF generation. |
| **W** | **Units & Percentages** | Verify that basis points vs. percentage returns are used consistently throughout. | **MEDIUM** | Ensure daily ES is consistently expressed in percentage (e.g. $3.42\%$, not $0.0342$ without label). |
| **X** | **Terminology Overclaims** | Identified overclaim phrases: (1) *"Gaussian models may suffice"* and (2) *"essential to prevent insolvency"*. | **HIGH** | Replace phrase (1) with: *"The incremental advantage of the Student-t specification is smaller in calm regimes, while the additional tail-risk protection becomes substantially larger during crisis regimes."* Replace phrase (2) with: *"important for avoiding material understatement of extreme portfolio losses."* |

---

## 3. Summary of Mandatory Remediations

1. **Cover Page Addition:** Introduce a professional title/cover page with Team Name (Trivia Titans), University of Ruhuna, Tracking Code (SAIFA-2026-9959521B), and competition identifiers, excluded from the 10-page main content limit.
2. **Main Content Page Budget:** Ensure Sections 1 through 10 span exactly 8 to 9 pages (strictly $\le 10$ pages).
3. **References & Appendix Separation:** Place bibliography and AI disclosure on an excluded terminal page.
4. **Tone & Claim Calibration:** Purge all causal overclaims and absolute statements; state Historical Simulation as overall #1 calibrator and Student-$t$ as best parametric copula.
5. **Actionable Recommendation Box:** Construct a single, unmissable callout box with the concrete 1-day/multi-day recommendation.
6. **Figure & Equation Visual QA:** Verify that every figure, table, and equation renders flawlessly without clipping.
