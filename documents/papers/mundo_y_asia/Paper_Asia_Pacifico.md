ATLANTES E4 · SCIENTIFIC MANUSCRIPT DRAFT · 28 NOVEMBER 2026

# Governance, medicine access and professional capacity associated with adult palliative-care services in curated Asia-Pacific: measurement, structure selection and sensitivity

### Curated Asia-Pacific · N=35 · synthesis I13

Fernando Cagigas and Laura Monzón. ATLANTES, Universidad de Navarra. Authorship order, affiliations and corresponding-author details remain for author confirmation.

Updated from the verified execution 20261128_174623_954450. Source paths and checksums identify the results used for the population stated above. This draft preserves outstanding author declarations and does not claim submission readiness.

## Abstract

Background. National palliative-care indicators describe institutional, medicine-access and professional functions. We examined the measurement properties of these functions, candidate structures and their associations with adult-service development.

Methods. This ecological cross-sectional analysis used 35 countries and territories in curated Asia-Pacific, with synthesis I13 as the outcome. The worldwide functional framework informed the regional analysis. The analysis proceeds through psychometrics, Gaussian structure discovery, case selection, case estimation, complementary analyses and sensitivity, and conclusions. Three expert-origin specifications (C1, C7, C9) were compared with the learned worldwide structure (C10-M) and a region-specific structure (C10-R). Observed composites were used; SEM pooling and completed-dataset bootstrap intervals for path products were distinguished.

Results. Parallel analysis retained one factor; the first eigenvalue was 6.216. A single index and three functional scores gave R²=0.769 and 0.793, respectively. C1, C7, C9 and C10-M shared an outcome R² of 0.793 because their final equations used the same predictors. The regional D059 structure omitted the direct governance-to-services path and gave R²=0.789. Its selection changed across prerequisite thresholds. The direct governance coefficient included zero; some indirect conclusions differed between percentile and BCa intervals.

Conclusions. A dominant common dimension is compatible with retaining functional distinctions for interpretation. Alternative structures describe related associations, while uncertainty, shared measurement and sensitivity limit causal or temporal claims. Indicator-level latent comparisons remain unestimated.

### Keywords

Palliative care; health systems; psychometrics; Gaussian networks; structural equation modelling; cross-national study; sensitivity analysis

## Background

Specialised palliative-care services are unevenly developed internationally. Access to pain relief and palliative care remains a health-system concern, while country-level indicators describe policy, medicines, professional activity and services [1] [2]. These domains may develop together, but their joint description does not reveal whether formal commitments, material access and operational activity are associated with the availability of specialised services in the same way.

The 2025 WorldMap provides a framework-based assessment and international ranking using WHO development indicators [3]. Its descriptive contribution establishes the setting for a different question: how do selected dimensions relate to specialised adult-service development when considered together? Our analysis does not create a replacement ranking, collect a new global survey or introduce a new statistical estimator. It examines relationships within an existing indicator framework and records how measurement and analytical decisions qualify those relationships.

Earlier international mapping linked levels of palliative-care development with national contextual characteristics, including income, human development and universal health coverage [4]. Such relationships make confounding by broader national development a central concern. A system with stronger governance may also have more resources, better information and more services. Conditional associations between the available palliative-care components cannot isolate policy effects from that context.

Applied studies offer complementary perspectives. A European comparative study of binding palliative-care laws distinguishes legal provisions from implementation and service performance [5]. Its design supports attention to that distinction; it does not identify the paths estimated here. Studies of advance care planning in Latin America and WHO indicator implementation in Benin emphasise country definitions, information sources and validation [6] [7]. Their findings do not validate our composite scores, but underline the importance of explaining what each national indicator represents. Population-based quantitative work on burdensome end-of-life care illustrates the value of defining an outcome before presenting multivariable associations [8]. Individual patient outcomes and national service-development scores remain different levels of analysis.

We asked how governance, medicine access and operational capacity are associated with specialised adult palliative-care services (I13), and how this description changes under the analytical sensitivities already performed. Our contribution is an applied analysis of these relationships, with explicit uncertainty and limitations. ATLANTES E4 supplies the reproducible analytical procedure for this application rather than a claim of universal methodological innovation.

This manuscript focuses on the curated Asia-Pacific population. It adapts the functional framework used in the companion worldwide study while retaining regional measurement and uncertainty. The results are presented in the order required to interpret the final models, starting with their measures.

## Methods

### Design, population and outcome

We conducted a retrospective secondary ecological cross-sectional analysis of country and territory scores in the WorldMap/WHO framework [2,3]. The analysis uses only the curated Asia-Pacific sample of 35 observations. Its I13 outcome is the synthesis “Integration Indicator (with mean)”, combining I13.P1 and a service-ratio level. Regional opioid-consumption coding also differs from the global source.

The recorded depuration rule excluded observations with at least five of fourteen indicators missing or an observed population below 100,000; unknown population alone did not trigger exclusion. The original regional source had 41 observations. The global and regional analyses share countries, and differences in coding prevent treating agreement as independent replication.

I13 represents development of specialised adult services, not patient outcomes, effective coverage or quality. It is not included arithmetically in the predictors. Shared reporting and conceptual overlap can nevertheless correlate measurement errors. Source versions, reference periods and source permissions remain subject to author confirmation.

### Measures and psychometric assessment

| Function | Indicators | Operationalisation |
| --- | --- | --- |
| G · governance | I3, I4, I5 | Mean: national plan, primary-care integration, authority |
| A · medicine access | I8, I9, I10 | Mean: opioids, medicine availability, oral morphine |
| C · professional capacity | I6, I7; I11, I12 | Mean of research and education submeans |
| Y · adult services | I13 | Synthesis regional score |

Ten of fourteen indicators form the three predictors. I1 and I2 supply distinct contextual content; I14 concerns paediatric services. Functional distinctions draw on the project’s prior framework and Laura Monzón’s conceptual rationale. Equal weights are the implemented operationalisation, not an assertion that the indicators are interchangeable or equally important for policy [9,10].

We examined observed eigenvalues and parallel analysis, alpha, HTMT, composite VIF and the recorded factor-model diagnostics. Reflective measurement assumes a common dimension behind indicators; formative measurement defines a function through contributing components. These interpretations must be considered before using covariance diagnostics as validity criteria. The single-index comparison contrasts U, an average of ten indicators, with M3 (G, A and C) and M3i (M3 plus A×C). Recorded internal leave-one-out Q² does not provide external validation of the full pipeline.

### Gaussian discovery and case selection

Gaussian construct-level candidates were compared using recorded AIC and BIC, keeping I13 as the outcome. Equivalent orientations were retained where fit did not distinguish them. Direct low-X/high-Y exceptions, compatible orders and CE-FDH necessary-condition diagnostics supplied additional descriptive criteria [21,22]. The selection synthesis reports Holm correction within six pairs in each unit; this is not presented as a global correction across every population. Thresholds 1.75, 2.50 and 3.25 assessed stability.

C1, C7 and C9 have expert origin according to the investigators; no new blinded expert-validation study is claimed. C1 specifies parallel access and capacity routes from governance, with their residual covariance. C7 specifies G→C→A→Y and C9 G→A→C→Y; all additional direct routes remain. C10-M uses the selected worldwide D071 structure. C10-M is reestimated in the regional sample and compared with its locally selected D059 structure, C10-R. These are exploratory associative alternatives, not preregistered tests of identified causal pathways.

### Case estimation and uncertainty

The main SEM outputs use 20 imputations. Likelihood-based coefficients and complete-data variances are pooled using Rubin rules [12,13]. Imputation in the project uses posterior IterativeImputer predictions and a nearby observed-donor projection; it is not asserted equivalent to a fully specified chained-equations PMM procedure [11]. Ordinal development scores are treated numerically, assuming equal spacing for this linear description.

Indirect estimates average equation-wise OLS path products across imputations. Their uncertainty uses 10,000 joint draws in a mixture of completed-dataset bootstraps, without reimputing within resamples. Percentile and BCa intervals are both retained [14–16]. Coverage and full integration of imputation uncertainty are not established. Products must not be reconstructed from rounded SEM coefficients. C10 intervals condition on the selected structure and do not include the uncertainty of selecting that structure.

### Complementary analyses, sensitivity and reporting

Complementary outputs include multivalue QCA, ordinal estimation, complete-composite cases, PLS and ridge where applicable, Bayesian sensitivity, moderation, omitted-confounding diagnostics and country influence. They answer different questions and are not independent votes. QCA distinguishes the four exact I13 development levels using cut points 1.75, 2.50 and 3.25, with crisp membership and the recorded 0.90 consistency thresholds. It replaces the historical percentile-calibrated high-services analysis; those results are not interchangeable. Task applicability and effective estimators are checked rather than inferred from file labels.

The editorial build reads the archived main results and the separate complete C10 campaign, with source paths and SHA256 hashes. It does not rerun estimation or claim that all tasks use the same number of completed datasets. Full numerical and textual outputs remain in the companion results report. Historical exploratory tasks labelled bifactor or ESEM are not treated as confirmatory measurement-model validation. A full original-indicator latent-versus-observed comparison remains pending [18].

## Results

![Figure 1](figuras/Paper_Asia_Pacifico_01.svg)

Figura 1. Reading order. These arrows show analytical dependencies and the order of presentation, not causal effects between the study variables.

## 1. Psychometrics

Parallel analysis retained 1 factor. The first two eigenvalues were 6.216 and 1.552; the first represented 62.2% of the summed eigenvalues of the ten standardised indicators. A dominant common dimension therefore requires acknowledgement. A second eigenvalue above one alone does not override parallel analysis, and component variance is distinct from outcome R².

| Diagnostic | Block or pair | Estimate |
| --- | --- | --- |
| Alpha | G | 0.832 |
| Alpha | Capacidad_Educacion | 0.468 |
| HTMT | G - A | 0.762 |
| HTMT | G - C | 1.025 |
| HTMT | A - C | 0.946 |
| VIF | G | 3.268 |
| VIF | A | 2.765 |
| VIF | C | 4.989 |

Education alpha was limited. High HTMT values indicated overlap rather than established discriminant validity; the governance–capacity value exceeded one in the regional sample. The simple reflective capacity model had poor recorded fit. Models with zero degrees of freedom supplied no test of global fit. These findings qualify a three-factor interpretation while leaving a content-based functional grouping available.

| Representation | R² | Q² LOOCV | AIC | BIC |
| --- | --- | --- | --- | --- |
| U | 0.769 | 0.743 | 56.028 | 59.138 |
| M3 | 0.793 | 0.745 | 56.265 | 62.487 |
| M3i | 0.822 | 0.772 | 52.944 | 60.720 |

The single and three-score representations retained similar predictive information. This does not establish equivalence or make a single score mandatory. Three scores preserve questions about functional differences and interactions. They are observed composites here: an estimated factor of already averaged scores is not a full three-factor model of the original indicators.

## 2. Gaussian networks

| Candidate | Mean BIC | Mean AIC | Retained after selection |
| --- | --- | --- | --- |
| D035 | 300.137 | 281.473 | No |
| D055 | 300.137 | 281.473 | No |
| D059 | 300.137 | 281.473 | Yes |

Several orientations shared fit. Gaussian fit therefore did not uniquely determine direction. The figure shows the candidate retained after the additional selection criteria described next; its arrows represent a specified candidate graph, not observed timing.

![Figure 2](figuras/Paper_Asia_Pacifico_02.svg)

Figura 2. Square layout: selected Gaussian candidate before SEM coefficient presentation. G=governance; A=medicine access; C=professional capacity; Y=adult services.

## 3. Selection of cases

| Case | Reason for inclusion |
| --- | --- |
| C1 | Reference functional model with access and capacity in parallel |
| C7 | Capacity before access, with all shortcuts retained |
| C9 | Access before capacity, with all shortcuts retained |
| C10-M | Worldwide D071 selected from discovery and prerequisite criteria |
| C10-R | Regional D059, retaining local restrictions |

The historical universe contains nine labels, with C6 withdrawn and eight active theoretical comparators. Retaining C1, C7 and C9 was not justified by a competition for the largest final R²: their final equations share predictors. The selection report documents the unselected models and their outputs. The expert-origin alternatives preserve substantively different questions, while C10 adds a reproducible data-informed candidate.

| Possible prerequisite X / Y | CE-FDH d | Bootstrap interval | Holm p, six pairs |
| --- | --- | --- | --- |
| G / A | 0.355 | [0.324, 0.627] | 0.001 |
| G / C | 0.287 | [0.287, 0.509] | 0.001 |
| A / G | 0.131 | [0.131, 0.291] | 0.002 |
| A / C | 0.201 | [0.201, 0.289] | 0.001 |
| C / G | 0.338 | [0.338, 0.486] | 0.001 |
| C / A | 0.513 | [0.506, 0.686] | 0.001 |

Necessity frontiers and observed exceptions qualify the ordering; a significant permutation diagnostic does not imply a strict prerequisite without exceptions. The selected candidate was D059. Stability over the three recorded thresholds was absent. The regional variant therefore remains a provisional adaptation alongside the transferred worldwide structure.

## 4. Case estimation

| Case | N | Outcome R² | Adjusted R² |
| --- | --- | --- | --- |
| C1 | 35 | 0.793 | 0.773 |
| C7 | 35 | 0.793 | 0.773 |
| C9 | 35 | 0.793 | 0.773 |
| C10M | 35 | 0.793 | 0.773 |
| C10R1 | 35 | 0.789 | 0.776 |

Coincident outcome R² follows the shared final predictors. It does not select between the C7 and C9 sequences. The paths below are unstandardised conditional associations. Dashed lines and † denote an interval including zero or non-evaluable inference; solid lines denote an evaluable Rubin 95% interval excluding zero, without proving causality.

### 4.1. C1

![Figure 3](figuras/Paper_Asia_Pacifico_03.svg)

Figura 3. Final SEM with coefficients. Diamond layout distinguishes estimated SEM from Gaussian discovery. Line style follows the Rubin interval; it does not evaluate the separate indirect product.

| Path | b | Rubin 95% interval |
| --- | --- | --- |
| A → I13 | 0.553 | [0.253, 0.853] |
| C → I13 | 0.398 | [0.037, 0.759] |
| G → A | 0.668 | [0.429, 0.907] |
| G → C | 0.873 | [0.681, 1.065] |
| G → I13 | 0.116 | [-0.197, 0.430] |

| Path product | Estimate | Percentile 95% | BCa 95% |
| --- | --- | --- | --- |
| G->A->I13 | 0.370 | [0.137, 0.692] | [0.126, 0.674] |
| G->C->I13 | 0.347 | [-0.107, 0.637] | [0.060, 0.753] |

Among 5 estimated paths, 4 Rubin intervals were entirely positive, 0 entirely negative and 1 included zero; 0 were unavailable. Individual-path intervals and the separately estimated product intervals answer different questions. These associations do not identify temporal mediation or effects of intervening on a predictor.

### 4.2. C7

![Figure 4](figuras/Paper_Asia_Pacifico_04.svg)

Figura 4. Final SEM with coefficients. Horizontal layout retains the full chain and all direct shortcuts. Line style follows the Rubin interval; it does not evaluate the separate indirect product.

| Path | b | Rubin 95% interval |
| --- | --- | --- |
| A → I13 | 0.553 | [0.253, 0.853] |
| C → A | 0.716 | [0.374, 1.058] |
| C → I13 | 0.398 | [0.037, 0.759] |
| G → A | 0.043 | [-0.320, 0.406] |
| G → C | 0.873 | [0.681, 1.065] |
| G → I13 | 0.116 | [-0.197, 0.430] |

| Path product | Estimate | Percentile 95% | BCa 95% |
| --- | --- | --- | --- |
| G->C->A->I13 | 0.345 | [0.108, 0.918] | [0.095, 0.875] |
| G->C->I13 | 0.347 | [-0.121, 0.628] | [0.061, 0.752] |
| G->A->I13 | 0.025 | [-0.413, 0.266] | [-0.339, 0.310] |

Among 6 estimated paths, 4 Rubin intervals were entirely positive, 0 entirely negative and 2 included zero; 0 were unavailable. Individual-path intervals and the separately estimated product intervals answer different questions. These associations do not identify temporal mediation or effects of intervening on a predictor.

### 4.3. C9

![Figure 5](figuras/Paper_Asia_Pacifico_05.svg)

Figura 5. Final SEM with coefficients. Horizontal layout retains the full chain and all direct shortcuts. Line style follows the Rubin interval; it does not evaluate the separate indirect product.

| Path | b | Rubin 95% interval |
| --- | --- | --- |
| A → C | 0.471 | [0.250, 0.692] |
| A → I13 | 0.553 | [0.253, 0.853] |
| C → I13 | 0.398 | [0.037, 0.759] |
| G → A | 0.668 | [0.429, 0.907] |
| G → C | 0.558 | [0.341, 0.775] |
| G → I13 | 0.116 | [-0.197, 0.430] |

| Path product | Estimate | Percentile 95% | BCa 95% |
| --- | --- | --- | --- |
| G->A->C->I13 | 0.125 | [-0.039, 0.267] | [0.004, 0.316] |
| G->A->I13 | 0.370 | [0.132, 0.693] | [0.124, 0.677] |
| G->C->I13 | 0.222 | [-0.109, 0.438] | [0.063, 0.594] |

Among 6 estimated paths, 5 Rubin intervals were entirely positive, 0 entirely negative and 1 included zero; 0 were unavailable. Individual-path intervals and the separately estimated product intervals answer different questions. These associations do not identify temporal mediation or effects of intervening on a predictor.

### 4.4. C10M

![Figure 6](figuras/Paper_Asia_Pacifico_06.svg)

Figura 6. Final SEM with coefficients. Diamond layout distinguishes estimated SEM from Gaussian discovery. Line style follows the Rubin interval; it does not evaluate the separate indirect product.

| Path | b | Rubin 95% interval |
| --- | --- | --- |
| A → I13 | 0.553 | [0.253, 0.853] |
| C → A | 0.750 | [0.566, 0.934] |
| C → G | 0.795 | [0.620, 0.970] |
| C → I13 | 0.398 | [0.031, 0.765] |
| G → I13 | 0.117 | [-0.197, 0.430] |

| Path product | Estimate | Percentile 95% | BCa 95% |
| --- | --- | --- | --- |
| C->A->I13 | 0.415 | [0.171, 0.703] | [0.158, 0.685] |
| C->G->I13 | 0.093 | [-0.113, 0.450] | [-0.121, 0.432] |

Among 5 estimated paths, 4 Rubin intervals were entirely positive, 0 entirely negative and 1 included zero; 0 were unavailable. Individual-path intervals and the separately estimated product intervals answer different questions. These associations do not identify temporal mediation or effects of intervening on a predictor.

This model is conditional on the learned and selected graph. A path absent from its specification is not an estimated zero association; the reported intervals do not incorporate structure-selection uncertainty.

### 4.5. C10R1

![Figure 7](figuras/Paper_Asia_Pacifico_07.svg)

Figura 7. Final SEM with coefficients. Diamond layout distinguishes estimated SEM from Gaussian discovery. Line style follows the Rubin interval; it does not evaluate the separate indirect product.

| Path | b | Rubin 95% interval |
| --- | --- | --- |
| A → I13 | 0.556 | [0.252, 0.861] |
| C → A | 0.750 | [0.566, 0.934] |
| C → G | 0.795 | [0.620, 0.970] |
| C → I13 | 0.488 | [0.207, 0.769] |

| Path product | Estimate | Percentile 95% | BCa 95% |
| --- | --- | --- | --- |
| C->A->I13 | 0.417 | [0.174, 0.675] | [0.173, 0.674] |

Among 4 estimated paths, 4 Rubin intervals were entirely positive, 0 entirely negative and 0 included zero; 0 were unavailable. Individual-path intervals and the separately estimated product intervals answer different questions. These associations do not identify temporal mediation or effects of intervening on a predictor.

This model is conditional on the learned and selected graph. A path absent from its specification is not an estimated zero association; the reported intervals do not incorporate structure-selection uncertainty.

## 5. Complementary analyses and sensitivity

### Configurational analysis

| Exact I13 level | Countries | Sufficient full configurations | Configurations with support >=5 |
| --- | --- | --- | --- |
| Emerging | 23 | 13 | 1 |
| Progressing | 2 | 2 | 0 |
| Established | 3 | 1 | 0 |
| Advanced | 7 | 2 | 0 |

| Advanced-level requirement | Necessity consistency | Intersection / outcome countries |
| --- | --- | --- |
| A>=Progressing | 1.000 | 7 / 7 |
| C>=Progressing | 1.000 | 7 / 7 |
| C>=Established | 1.000 | 7 / 7 |
| C>=Advanced | 1.000 | 7 / 7 |
| G>=Progressing | 1.000 | 7 / 7 |
| G>=Established | 1.000 | 7 / 7 |

The levels refer to exact outcome categories, whereas a minimum requirement uses a cumulative predictor threshold. Consistency and coverage are set-theoretic quantities, not regression fit. Small-support configurations remain visible and do not establish general sufficiency. This shared calculation is reported once for the model family; changing arrow order does not create independent configurational evidence.

### Estimation and uncertainty diagnostics

| Case | Complete-composite N | Maximum R-hat | Bayesian divergences | Actual FIML |
| --- | --- | --- | --- | --- |
| C1 | 35 | 1.000 | 8 | No |
| C7 | 35 | 1.000 | 4 | No |
| C9 | 35 | 1.000 | 4 | No |
| C10M | 35 | 1.000 | 40 | No |
| C10R1 | 35 | 1.000 | 1 | No |

Complete-composite counts refer to observed composites; means of available items can retain observations with missing original indicators. Among the 5 displayed cases, 0 were marked as actual FIML in their output. The Bayesian outputs recorded 57 divergences in total. R-hat and divergence diagnostics must both be considered; neither confirms the scientific model. Bayesian uncertainty is conditional on the cellwise average of completed datasets and does not fully integrate between-imputation uncertainty.

The companion report retains applicable ordinal, PLS, ridge, prior, interaction, omitted-confounding, missing-data and country-influence outputs for each case. Results not computed or not applicable are not counted as support. Fixed-imputation country omission does not propagate the full preparation process. Nominal intervals and exploratory multiplicity must be considered together [10,17].

The principal uncertainty conclusion is that regional path allocation remains sensitive to collinearity, selection thresholds and the indirect-interval procedure. Positive individual chain links do not settle the uncertainty of a product.

## Discussion

### What the ordered pipeline adds

Starting with psychometrics makes a tension explicit: the indicators share substantial general development, yet institutions, medicines and professional capacity remain different functions. The data support reporting both shared variation and functional detail. They do not certify three independent reflective constructs. This distinction explains why preserving three observed scores is defensible without claiming that the single-index alternative is statistically wrong.

Gaussian discovery exposes alternative structures that fit related patterns. Selection then states why an alternative is retained, before its coefficients are interpreted. C7 and C9 show how pathway decomposition changes with order even when final outcome R² remains the same. The learned structure is a further hypothesis derived from the same observations, rather than a causal mechanism independently discovered and confirmed.

### Implications for palliative-care systems

The findings support examining institutional arrangements, medicine access and professional development together when describing service development. They do not show that implementing one component will produce the estimated score change. A country profile can guide questions about constraints and mismatched functions; the estimated arrows cannot prescribe a universal sequence of reform.

For Asia-Pacific, the worldwide framework supplies a substantive starting point, while the regional diagnostics determine how cautiously its estimates should be read. The small curated sample, high block overlap and instability of regional structure selection favour a bounded regional interpretation. The missing direct governance route in C10-R is a model restriction, not evidence that governance is unimportant.

### Limitations and further analyses

Country-level cross-sectional associations cannot establish timing or individual-level relationships [19,22]. National development, resources and reporting practices may confound the paths. Auxiliaries used for imputation are not equivalent to socioeconomic adjustment in the SEM. Equal-spaced score treatment, fixed weights, shared informants and incomplete separation of constructs constrain interpretation. Flexible or equivalent models cannot identify a unique substantive mechanism.

Post-selection uncertainty, bootstrap coverage and full between-imputation uncertainty remain unresolved. The analysis has no external validation and no complete comparison between observed and indicator-level latent models. Later latent models would require explicit measurement specifications, identification, stable estimation and comparisons on the same population and outcome. Existing exploratory PCA or factor-score outputs cannot fill that gap retrospectively. Citations and author declarations inherited from the prior draft require the authors’ final verification.

## 6. Conclusions

The ordered analysis supports retaining governance, medicine access and professional capacity as functional descriptions while reporting their shared dimension and measurement limitations. Gaussian candidates and prerequisite criteria explain the selection of alternative structures; SEM and bootstrap quantify their conditional associations. Complementary analyses qualify the conclusions instead of resolving causal order. For curated Asia-Pacific, the regional structure and some path products remain sensitive, so the worldwide framework is an interpretive reference rather than a substitute for regional evidence.

## Declarations

### Ethics approval and consent to participate

[AUTHOR INPUT: institutional determination for this secondary country-level analysis and source permissions. No exemption is assumed.]

### Consent for publication

[AUTHOR INPUT: applicability and confirmed statement.]

### Availability of data and materials

Code and derived results are maintained in https://github.com/Fercagigas/WorlMap-System-Drivers. [AUTHOR INPUT: lawful original-data access, redistribution permissions, reviewer access, code licence and persistent versioned deposit.] Public visibility or unrestricted data rights are not assumed. Editorial reconstruction is verified separately from full statistical replication.

### Competing interests

[AUTHOR INPUT: verified disclosures for every author.]

### Funding

[AUTHOR INPUT: funders, grant identifiers and roles, or confirmed absence of funding.]

### Authors' contributions

[AUTHOR INPUT: approved authorship and contributor roles.]

### Acknowledgements

[AUTHOR INPUT: approved acknowledgements.]

### AI assistance

AI assistance was used in code and editorial preparation, including this draft. [AUTHOR INPUT: verify tools, versions, scope and required disclosure; confirm human review of scientific claims, code, figures, references and all final text.] AI is not an author.

## References

1. Knaul Felicia Marie, Farmer Paul E, Krakauer Eric L, De Lima Liliana, Bhadelia Afsan, Jiang Kwete Xiaoxiao. et al. Alleviating the access abyss in palliative care and pain relief—an imperative of universal health coverage: the Lancet Commission report. The Lancet. 2018. https://doi.org/10.1016/s0140-6736(17)32513-8

2. World Health Organization . Assessing the development of palliative care worldwide: a set of actionable indicators. Geneva: WHO. 2021. https://www.who.int/publications/i/item/9789240033351

3. Tripodoro Vilma A., Fidalgo Jesús Fernando López, Pons Juan José, Connor Stephen R., Garralda Eduardo, Bastos Fernanda. et al. First-Ever Global Ranking of Palliative Care: 2025 World Map Under the New WHO Framework. Journal of Pain and Symptom Management. 2025. https://doi.org/10.1016/j.jpainsymman.2025.07.026

4. Clark David, Baur Nicole, Clelland David, Garralda Eduardo, López-Fidalgo Jesús, Connor Stephen. et al. Mapping Levels of Palliative Care Development in 198 Countries: The Situation in 2017. Journal of Pain and Symptom Management. 2020. https://doi.org/10.1016/j.jpainsymman.2019.11.009

5. Carpén Timo P, Monzón-Llamas Laura, Hannon Breffni L, Pawłowski Leszek, Saarto Tiina H, Pöyhiä Reino T. et al. National palliative care laws in Europe: do they enable access and effectively promote the development of palliative care within health systems? A comparative multimethod analysis. European Journal of Public Health. 2026. https://doi.org/10.1093/eurpub/ckag147

6. Tardelli Natália Rocha, Fukushima Fernanda Bono, van der Steen Jenny T., Rodríguez Manuel Iván Cobas, Mikelyte Rasa, Forte Daniel Neves. et al. Mapping advance care planning and advance directives in Latin America. BMC Palliative Care. 2025. https://doi.org/10.1186/s12904-025-01849-5

7. Agbodande Kouessi Anthelme, Gnangnon Freddy, Assogba Mickael, Avakoudjo Josué, Azon Kouanou Angèle, Odoulamy Lisette. et al. Palliative care progress in Benin: a situation analysis using the WHO development indicators. BMC Palliative Care. 2024. https://doi.org/10.1186/s12904-024-01473-9

8. Mitchell Rebecca J, Delaney Geoffrey P, Arnolda Gaston, Liauw Winston, Phillips Jane L, Lystad Reidar P. et al. Potentially burdensome care at the end-of-life for cancer decedents: a retrospective population-wide study. BMC Palliative Care. 2024. https://doi.org/10.1186/s12904-024-01358-x

9. Bollen Kenneth, Lennox Richard. Conventional wisdom on measurement: A structural equation perspective.. Psychological Bulletin. 1991. https://doi.org/10.1037/0033-2909.110.2.305

10. Saisana M., Saltelli A., Tarantola S.. Uncertainty and Sensitivity Analysis Techniques as Tools for the Quality Assessment of Composite Indicators. Journal of the Royal Statistical Society Series A: Statistics in Society. 2005. https://doi.org/10.1111/j.1467-985x.2005.00350.x

11. Buuren Stef van, Groothuis-Oudshoorn Karin. mice: Multivariate Imputation by Chained Equations inR. Journal of Statistical Software. 2011. https://doi.org/10.18637/jss.v045.i03

12. Rubin Donald B.. Multiple Imputation for Nonresponse in Surveys. Wiley Series in Probability and Statistics. 1987. https://doi.org/10.1002/9780470316696

13. Barnard J, Rubin DB. Miscellanea. Small-sample degrees of freedom with multiple imputation. Biometrika. 1999. https://doi.org/10.1093/biomet/86.4.948

14. Efron Bradley. Better Bootstrap Confidence Intervals. Journal of the American Statistical Association. 1987. https://doi.org/10.1080/01621459.1987.10478410

15. Schomaker Michael, Heumann Christian. Bootstrap inference when using multiple imputation. Statistics in Medicine. 2018. https://doi.org/10.1002/sim.7654

16. Bartlett Jonathan W, Hughes Rachael A. Bootstrap inference for multiple imputation under uncongeniality and misspecification. Statistical Methods in Medical Research. 2020. https://doi.org/10.1177/0962280220932189

17. Morris Tim P., White Ian R., Crowther Michael J.. Using simulation studies to evaluate statistical methods. Statistics in Medicine. 2019. https://doi.org/10.1002/sim.8086

18. Sandve Geir Kjetil, Nekrutenko Anton, Taylor James, Hovig Eivind. Ten Simple Rules for Reproducible Computational Research. PLoS Computational Biology. 2013. https://doi.org/10.1371/journal.pcbi.1003285

19. Morgenstern Hal. Ecologic Studies in Epidemiology: Concepts, Principles, and Methods. Annual Review of Public Health. 1995. https://doi.org/10.1146/annurev.pu.16.050195.000425

20. Bareinboim Elias, Pearl Judea. Causal inference and the data-fusion problem. Proceedings of the National Academy of Sciences. 2016. https://doi.org/10.1073/pnas.1510507113

21. Epskamp S, Borsboom D, Fried EI. Estimating psychological networks and their accuracy: a tutorial paper. Behavior Research Methods. 2018. https://doi.org/10.3758/s13428-017-0862-1

22. Maxwell SE, Cole DA. Bias in cross-sectional analyses of longitudinal mediation. Psychological Methods. 2007. https://doi.org/10.1037/1082-989X.12.1.23

## Editorial provenance and companion material

Companion report: 3B_Resultados_Asia_Pacifico.pdf. Selection details: 2_Seleccion_Casuisticas.pdf. Full archived outputs and checksums are retained in the accompanying source manifest. This version reorganises the results around the six-stage pipeline and replaces the previous mixed-population emphasis with the stated study population.
