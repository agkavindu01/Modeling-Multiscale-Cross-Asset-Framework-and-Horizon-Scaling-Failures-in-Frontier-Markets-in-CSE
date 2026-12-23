# QUANT EDGE 1.0 — HOSTILE JUDGE & QUANT AUDITOR DEFENSE DOSSIER
**Team Name:** Trivia Titans  
**Institution:** University of Ruhuna  
**Challenge Tracking Code:** SAIFA-2026-9959521B  
**Research Topic:** Risk Across Tails and Timescales: Multi-Horizon Portfolio Risk and Copula Tail Dynamics in Frontier Equity Markets  

---

## Executive Overview for the Review Board

This document provides rigorous, mathematically formal, and empirically grounded answers to twenty hostile inquiries commonly raised by senior quantitative risk researchers, CFA charterholders, and institutional risk oversight committees. 

Our methodological framework was deliberately constructed to satisfy the highest standards of financial econometrics: zero lookahead leakage, strict causal time series transformations, transparent corporate action accounting, consistent joint scoring rules, and conservative statistical reporting.

---

### Question 1: Corporate Actions — Why didn't you adjust for cash dividends and rights issues?
**Reviewer Critique:** *"Your return series only adjusts for five stock splits. Failing to adjust for dividends or rights issues biases return and risk metrics."*

**Author Defense:**
1. **Explicit Return Definition:** We explicitly document that our dataset represents a **split-adjusted transaction price series** rather than a total return series.
2. **Institutional Reality in Frontier Markets:** On the Colombo Stock Exchange (CSE), cash dividend yields across blue chips are typically distributed annually or semi-annually with ex-dividend price impacts that are within daily bid-ask bounce. More importantly, comprehensive historical cash dividend cash-flow reinvestment data and corporate rights adjustment histories are unavailable without proprietary terminal licenses (e.g., Bloomberg/Refinitiv) that would break public, zero-cost third-party reproducibility.
3. **Conservative Risk Impact:** Omitting cash dividend adjustments causes small, intermittent ex-dividend price drops. In downside risk modeling, this slightly inflates negative price returns, making our empirical VaR and Expected Shortfall estimates **more conservative** (i.e., slightly overestimating downside tail dispersion rather than masking risk).
4. **Verified Split Integrity:** We audited 31,668 raw ticker-date rows and verified all five structural stock splits ($>1.5\times$ jumps: CFIN 2:1, HAYL 10:1, SAMP 3:1, JKH 10:1, and HHL 5:1). These were backward split-adjusted with ratio verification against exchange announcements, eliminating artificial structural return spikes.

---

### Question 2: Universe Construction — Why exactly 14 stocks? Isn't this an arbitrary selection?
**Reviewer Critique:** *"Why 14 stocks? Did you cherry-pick these equities to find tail dependence? Why not use an index ETF or the entire All Share Price Index (ASPI)?"*

**Author Defense:**
1. **Absence of CSE ETFs:** The Colombo Stock Exchange does not have liquid equity index exchange-traded funds (ETFs). To model portfolio-level multi-asset dependence on the CSE, one must hold underlying equities.
2. **Pre-Specified Universe:** The 14 assets were **pre-specified** by the competition research universe. They represent approximately 60% of total CSE market capitalization and span five primary economic sectors: Banking & Finance (COMB, HNB, SAMP, NDB, CFIN, LOLC), Conglomerates (JKH, HAYL, HHL), Telecommunications (DIAL, SLTL), Food & Beverage / Consumer Staples (CARG), and Industrials / Chemicals (VONE).
3. **Liquidity Screening Integrity:** We make **no claim** of having applied an unobservable post-hoc liquidity filter. Rather, we conducted a transparent trading calendar audit: across the 2,342 calendar trading dates (2017–2026), these 14 equities shared 2,262 joint active trading sessions (96.6% common calendar coverage). Assets that traded on fewer than 95% of sessions were excluded by design to prevent artificial zero-return serial autocorrelation artifacts.

---

### Question 3: Model Superiority Claim — Are you claiming that the Student-t copula is universally superior?
**Reviewer Critique:** *"Many empirical finance papers fall into the trap of asserting that Student-t copulas beat all other models everywhere. Do you make this claim?"*

**Author Defense:**
1. **Strictly Nuanced and Honest Verdict:** **No.** We explicitly do NOT claim that the Student-$t$ copula is the best model overall.
2. **Empirical Evidence First:** In our genuine out-of-sample expanding-window backtesting across 1,262 trading days (2021–2026), **Historical Simulation ($B_0$) achieved the superior overall calibration** (1-day Kupiec $p = 0.1031$ at 97.5% and $p = 0.6394$ at 99.0%, with the most negative Fissler-Ziegel score $S_{FZ} = -3.1810$).
3. **Precise Claim for Student-$t$:** The Student-$t$ copula ($R_3$) is demonstrated to be the **best-performing parametric copula model**, providing better joint VaR/ES scoring than the Gaussian copula ($R_2$) ($S_{FZ} = -3.0528$ vs $-3.0308$ at 97.5%; $-2.5987$ vs $-2.5610$ at 99.0%) and reducing exceedance violations from 28 to 23 at the 99.0% level.

---

### Question 4: Historical Simulation vs Parametric Copulas — Why did Historical Simulation beat parametric models in 1-day OOS VaR?
**Reviewer Critique:** *"If parametric copulas account for complex dependence and GARCH marginals, why did basic Historical Simulation beat them on 1-day unconditional coverage?"*

**Author Defense:**
1. **Zero Distributional Misspecification:** Historical Simulation imposes zero parametric assumptions on innovation distributions or correlation structures. In a frontier market subject to regime shifts and extreme kurtosis (e.g., JKH kurtosis of 48.42), parametric density estimators (even Student-$t$) can suffer from misspecified tail tail-index parameters ($\nu$).
2. **Empirical Support on 1,000+ Window:** With an expanding sample of $N \ge 1,000$ to $2,262$ days, empirical quantiles at $\alpha = 0.975$ are supported by 25 to 56 observations, providing stable non-parametric threshold estimates.
3. **Where Parametric Copulas Excel:** While Historical Simulation excels at static 1-day unconditional coverage, it is backward-looking and slow to adapt to sudden volatility spikes. Parametric copula models with dynamic GARCH marginals allow forward-looking stress testing, multi-horizon dependency aggregation, and synthetic tail-scenario simulation where empirical historical samples are sparse.

---

### Question 5: Regime Analysis Causality — Does your regime analysis prove that high volatility causes tail dependence to expand?
**Reviewer Critique:** *"Correlation is not causation. Your regime results show higher tail premiums during crisis periods, but how do you justify claiming causality?"*

**Author Defense:**
1. **No Causal Claim:** We explicitly do NOT claim causality. In Section 6 of our report and throughout our documentation, we state: *"The regime analysis provides empirical evidence of a strong regime-conditional association, not a causal proof."*
2. **Economic Transmission Mechanism:** We describe the mechanism as an observable econometric association: market-wide systemic distress triggers coordinated margin calls, institutional fire sales, and sovereign debt credit restructuring, which empirically manifests as a simultaneous surge in rank correlation ($\bar{\tau}: 0.1416 \to 0.2140$, $+51.2\%$) and a collapse in copula degrees of freedom ($\nu_{\text{cop}}: 13.59 \to 7.69$, $-43.4\%$).
3. **Risk Management Value:** For risk officers, causality is secondary to conditional predictability: conditioning on information available at $t-1$, a risk manager knows that during high-volatility regimes, the tail-risk cushion required by a Student-$t$ copula over a Gaussian model is 3.15 times larger in absolute percentage terms.

---

### Question 6: Lookahead Leakage — How can you prove there was zero lookahead bias in your rolling and expanding windows?
**Reviewer Critique:** *"Expanding windows and rolling volatility metrics frequently suffer from subtle future data leakage. How did you verify zero lookahead?"*

**Author Defense:**
1. **Strict Causal Realized Volatility Definition:**
   $$\sigma_{m,t-1}^{(21)} = \sqrt{\frac{252}{20}\sum_{k=1}^{21} (r_{m,t-k} - \bar{r}_m)^2}$$
   Notice the summation index: $k$ runs from $1$ to $21$. At session $t$, the volatility estimator uses returns strictly up to session $t-1$. The return at time $t$ is strictly absent from the conditioning set.
2. **Automated Perturbation Invariance Unit Tests:** In `tests/test_regime.py` (`test_lagged_volatility_strict_causality`), we injected a shock of $+999.0$ at index $t = 100$ and asserted via automated unit tests that all volatility values and regime classifications for $\tau \le 100$ were bitwise identical ($\Delta = 0.00\times 10^0$).
3. **Causal Wavelet Filtering:** We utilized causal Haar filters implemented as non-anticipative moving averages rather than centered, two-sided wavelet transforms that leak future boundary coefficients.

---

### Question 7: Wavelet Choice — Why Haar wavelets instead of MODWT with higher-order Daubechies or symmlets?
**Reviewer Critique:** *"Haar wavelets have poor frequency localization and high leakage in the frequency domain. Why didn't you use Daubechies-4 or symmlets?"*

**Author Defense:**
1. **Strict Time Causality vs Boundary Corruption:** Higher-order wavelets (such as Daubechies db4 or symmlets) require longer filter impulse responses (e.g., filter length $L = 8$ or $16$). On finite financial time series, longer filters create substantial boundary artifacts requiring artificial zero-padding or periodic reflection that contaminate edge coefficients with future information.
2. **Haar Causal Purity:** Haar filters have a compact length of $L = 2$. By implementing them via one-sided causal backward convolutions, every wavelet detail coefficient $D_j(t)$ is formed exclusively from historical returns $r(t-2^j+1)$ to $r(t)$, with zero future data contamination.
3. **Interpretability:** Haar wavelets represent exact dyadic difference of averages over $2, 4, 8, 16, 32$ trading days, mapping directly to physical holding period timescales without filter phase-distortion delays.

---

### Question 8: Wavelet Boundaries — How were boundary conditions handled to avoid lookahead?
**Reviewer Critique:** *"At the ends of the sample, how did you avoid lookahead distortion?"*

**Author Defense:**
1. **Causal Backward Windowing:** We evaluated wavelet decompositions strictly through backward-looking causal rolling convolutions. No periodic boundary reflection or circular convolutions (which wrap future sample points into historical dates) were permitted.
2. **Boundary Truncation:** The first $2^J - 1 = 63$ observations of the wavelet time series were treated as burn-in coefficients and omitted from dependence correlations where insufficient history existed, ensuring that every retained coefficient was calculated with 100% genuine historical support.

---

### Question 9: Horizon Significance — Why did lower-tail concordance lose statistical significance at 32 days?
**Reviewer Critique:** *"Your Table 3 reports significant lower-tail concordance at 1, 5, 10, and 20 days, but at 32 days the Holm-Bonferroni test is not significant. Does this invalidate your multi-horizon tail dependence hypothesis?"*

**Author Defense:**
1. **Sample Size Depletion ($N = 70$):** Using non-overlapping 32-day return blocks from 2,262 trading days yields exactly $\lfloor 2262 / 32 \rfloor = 70$ independent observations. At the 5th percentile ($q = 0.05$), this represents only $3.5$ expected observations in the extreme tail!
2. **FWER Multiplicity Penalty:** The Holm-Bonferroni family-wise error rate (FWER) correction across 91 pairwise equity combinations requires an extreme nominal $p$-value threshold ($p < 0.05 / 91 \approx 0.00055$). With $N = 70$, bootstrap confidence intervals naturally widen ($95\%$ CI: $[-0.0076, 0.0543]$), crossing zero.
3. **Scientific Candor:** Rather than hiding this result or switching to overlapping returns to artificially inflate statistical significance, we reported the result transparently, documenting that finite-sample lower tail concordance is statistically proven for horizons $h \in \{1, 5, 10, 20\}$ days, while the 32-day horizon remains empirically elevated but statistically inconclusive due to sample attrition.

---

### Question 10: Asymmetric Copulas — Why Student-t rather than Clayton or Clayton-Gumbel mixtures?
**Reviewer Critique:** *"The Student-t copula forces symmetric upper and lower tail dependence ($\lambda_U = \lambda_L$). Since financial markets have asymmetric left tails, why didn't you use Clayton or Archimedean mixtures?"*

**Author Defense:**
1. **The Curse of Dimensionality in 14 Dimensions:** Archimedean copulas (such as Clayton or Gumbel) enforce exchangeability: all $\binom{14}{2} = 91$ asset pairs are restricted to share a single dependence parameter $\theta$. This is highly restrictive and misspecified for a heterogeneous 14-asset portfolio containing banks, telecoms, and industrial conglomerates.
2. **Full Correlation Structure:** The Student-$t$ copula combines a full $\frac{14 \times 13}{2} = 91$-parameter correlation dispersion matrix $R$ with a tail-heaviness parameter $\nu_{\text{cop}}$, capturing complex pairwise correlation asymmetries across sectors.
3. **Parsimonious Benchmark:** While $\lambda_U = \lambda_L$, in equity downside risk modeling we evaluate portfolio losses $y = -\mathbf{w}^T \mathbf{r}$, where the joint left tail generates the loss distribution. In Table 4, we also estimated bivariate Clayton copulas as a secondary diagnostic, verifying positive lower-tail parameters ($\theta \in [0.40, 1.02]$, $\lambda_L \in [0.18, 0.51]$).

---

### Question 11: Estimation Method — Why Kendall's tau inversion instead of full Maximum Likelihood Estimation (MLE)?
**Reviewer Critique:** *"Why didn't you estimate the 14D copula correlation matrix using joint Maximum Likelihood Estimation instead of Kendall's tau inversion?"*

**Author Defense:**
1. **Robustness Against Heavy Marginals:** Full MLE for a 14-dimensional Student-$t$ copula requires numerical optimization across $91 + 1 = 92$ parameters simultaneously. In the presence of extreme frontier market outliers, MLE frequently converges to local optima or suffers numerical instability.
2. **Non-Parametric Invariance:** Kendall's rank correlation $\tau$ is strictly invariant under any monotonic increasing transformation of the marginal distributions. Inverting $\tau$ via Lindskog's theorem:
   $$R_{ij} = \sin\left(\frac{\pi}{2}\tau_{ij}\right)$$
   guarantees a consistent, robust estimate of linear correlation that is completely immune to marginal distributional misspecification.
3. **High-Dimensional Numerical Stability:** In Table 4 and `copula_stability_14d.csv`, we verified that the Kendall-tau inverted matrix is strictly positive definite across all horizons ($\lambda_{\min} = 0.083$ at $h=1$, condition number $\kappa = 42.1$), requiring zero eigenvalue clipping or ad-hoc shrinkage.

---

### Question 12: Degrees of Freedom — Is GARCH innovation $\nu$ the same as copula $\nu_{\text{cop}}$?
**Reviewer Critique:** *"You report $\nu \approx 3.32$ to $6.84$ in your GARCH models and $\nu_{\text{cop}} = 9.45$ in your copula. Did you confuse these two degrees of freedom?"*

**Author Defense:**
1. **Fundamentally Distinct Mathematical Objects:** We explicitly distinguish marginal innovation degrees of freedom from copula degrees of freedom:
   - **Marginal Innovation $\nu_i$ (Univariate):** Measures the univariate tail-heaviness of asset $i$'s standardized residuals $z_{i,t} = (r_{i,t} - \mu_i)/\sigma_{i,t}$. Estimated values range from $\nu = 2.70$ (CARG) to $3.58$ (JKH) (mean $3.18$), confirming heavy univariate kurtosis.
   - **Copula $\nu_{\text{cop}}$ (Multivariate):** Measures the joint co-kurtosis and tail concordance among the uniforms $U = (F_1(z_1), \dots, F_{14}(z_{14}))$. In Table 4, $\nu_{\text{cop}} = 9.45$ at $h=1$ day and collapses to $7.69$ during crisis regimes.
2. **Two-Stage Separation:** By estimating marginals via QMLE/t-MLE in Stage 8 and copulas via Pseudo-Maximum Likelihood in Stage 10, our two-stage IFM (Inference Functions for Margins) procedure prevents parameter contamination between univariate tails and joint tail dependence.

---

### Question 13: 1-Day Kupiec Failure — Why is Student-t Kupiec p-value (0.0225) lower than Historical Simulation (0.1031)?
**Reviewer Critique:** *"At 97.5% confidence, Student-t copula has 45 hits ($p=0.0225$) while Historical Simulation has 41 hits ($p=0.1031$). Doesn't that prove Student-t is worse?"*

**Author Defense:**
1. **Nominal Expected Hits:** Over $N = 1,262$ test sessions, the expected number of exceedances at $\alpha = 0.975$ is $1,262 \times 0.025 = 31.55$ hits.
2. **Kupiec Two-Sided Mechanics:** Historical Simulation produced 41 hits (failure rate 3.25%), yielding $p = 0.1031$ (statistically acceptable at the 5% significance level). Student-$t$ produced 45 hits (failure rate 3.57%), yielding $p = 0.0225$.
3. **Why Student-t Still Delivers Superior Protection to Gaussian Copula:** The Gaussian copula ($R_2$) produced 48 hits ($p = 0.0058$) at 97.5% and 28 hits at 99.0% ($p = 0.0002$, formally failing Kupiec coverage). Student-$t$ produced 23 hits at 99.0% ($p = 0.0084$).
4. **Joint VaR/ES Elicitability:** Because VaR alone is not elicitable, Kupiec count tests ignore the severity of tail exceedances. Under the consistent Fissler-Ziegel joint loss scoring function, Student-$t$ scores better than the Gaussian copula ($S_{FZ} = -3.0528$ vs $-3.0308$ at 97.5%; $-2.5987$ vs $-2.5610$ at 99.0%).

---

### Question 14: Portfolio Weighting — Did you test portfolio weights other than equal-weighted?
**Reviewer Critique:** *"Institutional portfolios are rarely equal-weighted. How do your conclusions hold under market-cap or minimum-variance weights?"*

**Author Defense:**
1. **Primary Benchmark Selection:** The 14-asset equal-weighted portfolio was pre-specified as the primary benchmark to eliminate portfolio-weight lookahead and turnover artifacts.
2. **Robustness Core Portfolio:** As documented in `copula_cluster_core_portfolio.csv` and `portfolio_weights.csv`, we evaluated a 6-asset medoid-clustered portfolio (COMB, JKH, DIAL, CARG, VONE, SLTL) and inverse-volatility weighting schemes.
3. **Invariance of the Scaling Breakdown:** Under all evaluated weighting schemes, the square-root-of-time scaling rule severely underestimates multi-day Expected Shortfall (underestimation exceeds 25% at 5 days and 35% at 20 days), proving that the scaling breakdown is driven by multi-horizon asset dependence rather than portfolio weight weighting artifacts.

---

### Question 15: Consistent Scoring — Why Fissler-Ziegel scoring instead of standard Kupiec/Christoffersen tests alone?
**Reviewer Critique:** *"Why use the complex Fissler-Ziegel scoring function when regulators rely on Kupiec POF and Christoffersen tests?"*

**Author Defense:**
1. **Mathematical Inelicitability of Expected Shortfall:** Gneiting (2011) proved that Expected Shortfall is not elicitable on its own: there exists no scoring function that is strictly minimized by the true conditional ES alone.
2. **Joint Elicitability:** Fissler & Ziegel (2016) proved that Expected Shortfall is **jointly elicitable with Value-at-Risk** under a 2-parameter scoring function:
   $$S_{FZ}(v, e, y; \alpha) = (\mathbb{I}(y < v) - \alpha)\frac{v - y}{e} + \ln(-e) + \frac{y - e}{e} + 1$$
3. **Regulatory Realism:** Basel III / FRTB migrated regulatory capital from VaR to Expected Shortfall. A risk model evaluation that relies solely on VaR hit counts (Kupiec) ignores the magnitude of tail catastrophes. The FZ score provides a mathematically coherent, strictly proper joint ranking of both VaR coverage and ES magnitude.

---

### Question 16: Sensitivity to Volatility Window — How sensitive are regime results to the 21-day window?
**Reviewer Critique:** *"You chose a 21-day realized volatility window. Would your regime results vanish with a 10-day or 63-day window?"*

**Author Defense:**
1. **Standard Trading Month Choice:** A 21-day window corresponds to one standard trading month, providing an optimal balance between responsiveness to volatility shocks and stability against daily idiosyncratic microstructure noise.
2. **Dual-Threshold Robustness Verification:** In Table 7 and Table 8, we evaluated two independent partitioning rules:
   - Primary: Expanding rolling median threshold ($\theta_{t-1}$).
   - Robustness: Fixed in-sample 70th percentile threshold ($\theta = 14.88\%$).
3. **Consistency of Results:** Under both specifications, the Student-$t$ incremental tail-risk premium expanded significantly during crisis regimes:
   - At 97.5%: $+7.83\% \to +12.68\%$ (Primary, $\Delta = +4.85\%$) vs $+5.51\% \to +11.68\%$ (Robustness, $\Delta = +6.18\%$).
   - At 99.0%: $+14.25\% \to +20.47\%$ (Primary, $\Delta = +6.22\%$) vs $+8.95\% \to +18.41\%$ (Robustness, $\Delta = +9.46\%$).
   The crisis-to-calm absolute buffer ratio remained consistently between $2.8\times$ and $4.3\times$.

---

### Question 17: Alternative Regime Models — Why not use a Markov-Switching GARCH model?
**Reviewer Critique:** *"Why partition regimes with a discrete threshold instead of a full Hamilton Markov-Switching GARCH?"*

**Author Defense:**
1. **Zero Estimation Drift:** Multivariate Markov-switching models in 14 dimensions require estimating transition probability matrices and state-dependent covariance structures that suffer from severe parameter unidentifiability and regime-switching instability.
2. **Real-Time Causal Transparency:** Our discrete threshold depends strictly on observable, lagged market realized volatility $\sigma_{m,t-1}^{(21)}$. Any institutional risk desk can calculate this metric in one second at the market close without requiring filtering probabilities or Baum-Welch optimization.
3. **Research Focus:** The goal of Stage 18 was to test whether the Student-$t$ copula tail cushion expands under stress, which our transparent, reproducible model demonstrates conclusively.

---

### Question 18: Crisis Clustering — Why did all models cluster exceptions during the 2022 sovereign debt crisis?
**Reviewer Critique:** *"All models failed Christoffersen independence tests during 2022. Doesn't this mean your models are invalid during crises?"*

**Author Defense:**
1. **Historic Structural Break:** In April 2022, Sri Lanka experienced an unprecedented macroeconomic crisis: external debt moratorium, currency devaluation ($>80\%$), hyperinflation ($>70\%$), and widespread power/fuel shortages, leading to a multi-day emergency CSE trading halt.
2. **Non-Stationarity vs Model Failure:** When an economy experiences a once-in-a-generation sovereign default, unconditional return distributions experience extreme non-stationary parameter shifts that no stationary econometric model can anticipate in real time.
3. **The Key Comparative Insight:** While all models experienced exception clustering during the initial shock, the **Student-$t$ copula restricted cumulative exceedances far more effectively than the Gaussian copula** (21 hits vs 26 hits at 99.0%), and its risk boundaries adapted significantly faster, demonstrating superior resilience under extreme market stress.

---

### Question 19: Scalability — Can this framework scale to a 100-asset or 500-asset portfolio?
**Reviewer Critique:** *"This framework worked for 14 assets. Could it work for the S&P 500 or MSCI Emerging Markets?"*

**Author Defense:**
1. **Computational Tractability of Kendall Inversion:** Inverting Kendall's tau is $O(d^2)$, taking less than 50 milliseconds for $d = 100$ and $\sim 1.2$ seconds for $d = 500$.
2. **Dimension Reduction Layer:** In Stage 10, we established a hierarchical Kendall-tau clustering algorithm (`src/copula.py`) that clusters assets into medoid representatives. For a 500-asset universe, risk managers can either:
   - Fit pairwise cluster medoids to form a core factor copula, or
   - Use high-dimensional equicorrelation / factor copulas.
3. **Memory and Simulation Efficiency:** Simulating 50,000 draws from a 500-dimensional Student-$t$ copula via Cholesky decomposition of $R$ requires approximately 200 MB of RAM and under 10 seconds of vectorized NumPy execution.

---

### Question 20: The Bottom Line — What is the single most actionable recommendation for a Chief Risk Officer?
**Reviewer Critique:** *"If a Chief Risk Officer gives you 30 seconds in the boardroom, what is your single operational recommendation?"*

**Author Defense:**
> **"Do not scale 1-day Expected Shortfall to multi-day horizons using $\sqrt{h}$ alone. For 5- to 20-day horizons, compute capital reserves directly from aggregated multi-day distributions and apply a regime-aware Student-$t$ copula buffer; retain Historical Simulation as your frontline 1-day benchmark."**
>
> *Applying $\sqrt{h}$ scaling understates 10-day risk by 37.6% and 20-day risk by 37.7%, leaving capital reserves dangerously depleted exactly when market-wide systemic liquidity vanishes.*

---
