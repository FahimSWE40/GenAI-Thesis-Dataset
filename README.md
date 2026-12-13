# GenAI Dependence and Student Outcomes: Survey Dataset from Bangladeshi Undergraduates

Version 1.0 · December 2026

## Summary
Item-level survey answers from 326 undergraduate students in Bangladesh who use generative AI (GenAI) tools such as ChatGPT, Gemini and Copilot for their studies. The survey measured GenAI dependence, cognitive offloading, AI literacy, critical thinking disposition, preference for people over AI chatbots, human connectedness and self-efficacy with 35 five-point items. It also records background data, GenAI tools used, how often and for what, and two attention checks.

These are the data analysed in the study "Effects of GenAI Dependence on Critical Thinking, Social Connectivity, and Self-Efficacy among Bangladeshi University Students" 

Author: Fahim Bin Forhad. Department of Software Engineering, Daffodil International University, Dhaka, Bangladesh. 
Supervisor: DR. Md. Abdul Kader. Department of Software Engineering, Daffodil International University, Dhaka, Bangladesh.

## Files
| File | What it holds |
|---|---|
| GenAI_Dependence_Survey_Data.csv | The dataset: 326 rows (one per student) x 81 columns, coded answers |
| GenAI_Dependence_Survey_Data.xlsx | The same data (sheet "Data") and the data dictionary (sheet "Data_Dictionary") |
| Data_Dictionary.csv | Every column: item code, exact question wording, answer codes, missing-value rule |

## Data collection
- Cross-sectional survey, convenience sample, October-November 2026.
- Online form (12 October to 9 November 2026) and printed paper forms. Paper forms were typed into a structured entry workbook, and both sources use one coding scheme.
- Bilingual questionnaire (English and Bangla), version 2.9. The exact wording of every item is in the data dictionary.
- Participants: students aged 18 or over, studying for a bachelor's (honours) degree in Bangladesh, who had used a GenAI tool for their studies in the last 6 months. All gave informed consent before answering.

## Samples
| Step | n |
|---|---|
| Responses received (122 online + 233 paper) | 355 |
| Not valid (online test, withdrawn, too-fast or repeat-device submissions) | 19 removed |
| Missing answers on any of the 35 items (complete-case rule) | 10 removed |
| **Robustness sample: all rows of this file** | **326** |
| Failed at least one attention check (attention_pass = 0) | 108 |
| **Primary sample: primary_sample = 1** | **218** |

resp_id keeps the row number of the merged 355-row file, so its gaps are the 29 removed responses.

## Coding
- All 35 items use a 1-5 scale. SC items: 1 = Always an AI chatbot to 5 = Always a person. All other items: 1 = Strongly disagree to 5 = Strongly agree.
- Constructs and items: GD = GD1, GD2, GD4, GD5, GD8; CO = CO2, CO3, CO5, CO6; AL = AL4-AL8; CT = CT2, CT3, CT4, CT8, CT9; SC = SC1, SC2, SC4, SC6, SC7, SC9; HC = HC1, HC3, HC4, HC5, HC6; SE = ASE1-ASE4, GSE1.
- HC6 ("I often feel lonely") is stored as answered. Reverse it (6 - HC6) before scoring HC.
- Construct scores are the mean of their items.
- ATT (correct = 4) and ATT2 (correct = 2) are attention checks, not part of any score.
- Tick-box questions (USE1, USE5, USE10) have one 0/1 column per option.
- Blank = not answered. The only blanks are in cgpa_grp (51 students; optional).

## Privacy
No names, student IDs, email addresses or contact details were collected. Institution names, all free-text answers and online administrative fields (submission codes, timestamps, device data) were removed. Background data are broad categories only.

## Ethics
The study received ethics approval at Daffodil International University. Participation was voluntary and anonymous.

## Licence
CC BY 4.0. Please cite this dataset and the related article when you use it.

## Repository files

[Dataset.csv](Dataset.csv) is an identical copy of the release CSV for existing links. The original raw survey is excluded from this release.

- [Construct scores](data/Dataset.csv) includes resp_id, primary_sample and seven means for all 326 students. Join by resp_id. The self-efficacy score is named SE_mean.
- [Sample flow](data/sample-flow.csv) shows the number remaining after each screening step.
- [Descriptive statistics](data/construct-descriptives.csv), [Pearson correlations](analysis/construct-correlations.csv) and [tools and purposes](data/tools-and-purposes.csv) use the 218 primary participants. Multiple selections were allowed, so percentages can sum to more than 100%.

Run `python rebuild.py` with pandas and SciPy installed to regenerate the five derived tables from the named release CSV and dictionary. The script checks the cohort sizes and attention flags. Counts before complete-case screening come from the sample description above.

### Previous model results

The [archived SEM and machine learning tables](archive/previous-models/) used the previous cohorts (219 primary and 327 robustness). They do not describe this release. The final dataset package did not include the original modelling scripts or updated estimates.
