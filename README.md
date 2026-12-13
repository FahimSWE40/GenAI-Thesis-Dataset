# GenAI Dependence Thesis Dataset

The original survey dataset, de-identified respondent-level construct scores, and aggregate analysis tables for *Effects of GenAI Dependence on Critical Thinking, Social Connectivity, and Self-Efficacy among Bangladeshi University Students*, by Fahim Bin Forhad, Department of Software Engineering, Daffodil International University.

## Study and sample

This cross-sectional study surveyed undergraduate students in Bangladesh who were at least 18 and had used generative AI for study in the previous six months. Participants were recruited by convenience sampling and completed a bilingual English–Bangla questionnaire online or on paper. The questionnaire used five-point response scales for the measured constructs.

[Open the online survey](https://gen-ai-survey.vercel.app/)

Of 355 collected responses, 336 were marked valid. The primary analysis used 219 valid responses with complete data on all 30 model items and both attention checks passed. The robustness analysis used 327 valid responses with complete model data and retained respondents who failed an attention check. Both cohorts come from the same survey. The intermediate count of 226 in the sample-flow table represents the strict screening flag before the final complete-item requirement.

| Code | Construct |
|---|---|
| GD | GenAI dependence |
| CO | Cognitive offloading, or delegating thinking tasks to GenAI |
| AL | AI literacy |
| CT | Self-reported critical thinking |
| SC | Preference for people over AI chatbots |
| HC | Human connectedness |
| ASE | Academic self-efficacy |

## Analysis tools

- **SPSS, Python, and R** supported screening and preliminary analyses, including descriptive statistics, Cronbach’s alpha, Pearson correlations, Welch tests with Holm adjustment for survey mode, and a principal-component screen for common method variance.
- **R and SEMinR** estimated partial least squares structural equation models (PLS-SEM) with 5,000 bootstrap draws. The models assessed reliability and validity, direct and indirect associations, and whether AI literacy moderated the dependence–offloading association.
- **Python, scikit-learn, and XGBoost** compared a mean-prediction baseline, elastic net, random forest, and XGBoost. Model selection used five-fold cross-validation on 175 training cases. Evaluation used 44 held-out cases and reported MAE, RMSE, and R². Paired bootstrap intervals quantified improvement over baseline. Permutation importance and SHAP were used to examine feature contributions.

## Files

| File | Contents |
|---|---|
| [Dataset.csv](Dataset.csv) | Original survey file with 355 response records and 94 columns, including screening flags, background and usage fields, item responses, and source construct means |
| [data/Dataset.csv](data/Dataset.csv) | One row per respondent in the 327-person robustness cohort, with seven construct means and a primary-cohort indicator |
| [data/sample-flow.csv](data/sample-flow.csv) | Counts at collection, validation and analysis screening stages |
| [data/construct-descriptives.csv](data/construct-descriptives.csv) | Primary sample means, standard deviations and distribution statistics by construct |
| [data/tools-and-purposes.csv](data/tools-and-purposes.csv) | Counts and percentages by tool and academic purpose, using 219 as the denominator |
| [analysis/construct-correlations.csv](analysis/construct-correlations.csv) | Pairwise construct correlations |
| [analysis/sem-measurement.csv](analysis/sem-measurement.csv) | Primary measurement model reliability and validity statistics |
| [analysis/sem-paths-by-cohort.csv](analysis/sem-paths-by-cohort.csv) | Standardized path estimates and bootstrap intervals in both cohorts |
| [analysis/sem-effects-primary.csv](analysis/sem-effects-primary.csv) | Primary direct, indirect and total estimates by outcome |
| [analysis/sem-effects-robustness.csv](analysis/sem-effects-robustness.csv) | Robustness direct, indirect and total estimates by outcome |
| [analysis/ml-heldout-metrics.csv](analysis/ml-heldout-metrics.csv) | Selected models, feature sets and test performance by outcome |
| [analysis/ml-baseline-gain-ci.csv](analysis/ml-baseline-gain-ci.csv) | Bootstrap intervals for baseline MAE minus model MAE. Positive values favor the model. |

The root `Dataset.csv` preserves the original file byte for byte. It includes records that did not qualify for analysis. The source score columns are preserved as supplied.

In the de-identified `data/Dataset.csv`, use all 327 rows for the robustness cohort or filter `in_primary_sample` to `1` for the 219-person primary cohort. The `_mean` columns average the finalized model items for each construct on a 1–5 scale. The rows are shuffled. This file supports score-level analyses using the same cohort sizes as the thesis.

The other CSVs come from the thesis draft v3 results and analysis tables. Cite the thesis author and title when referencing the study, and identify the relevant repository table and commit when using these data.
