from pathlib import Path
import pandas as pd
from scipy import stats

root = Path(__file__).resolve().parent
df = pd.read_csv(root / "GenAI_Dependence_Survey_Data.csv")
dictionary = pd.read_csv(root / "Data_Dictionary.csv").set_index("variable")
assert list(dictionary.index) == list(df.columns)
assert df.shape == (326, 81) and df.resp_id.is_unique
passed = df.ATT.eq(4) & df.ATT2.eq(2)
assert passed.sum() == 218
assert passed.equals(df.primary_sample.astype(bool)) and passed.equals(df.attention_pass.astype(bool))

groups = {
    "GD": "GD1 GD2 GD4 GD5 GD8",
    "CO": "CO2 CO3 CO5 CO6",
    "AL": "AL4 AL5 AL6 AL7 AL8",
    "CT": "CT2 CT3 CT4 CT8 CT9",
    "SC": "SC1 SC2 SC4 SC6 SC7 SC9",
    "HC": "HC1 HC3 HC4 HC5 HC6",
    "SE": "ASE1 ASE2 ASE3 ASE4 GSE1",
}
df["HC6"] = 6 - df.HC6
scores = df[["resp_id", "primary_sample"]].copy()
for name, items in groups.items():
    values = df[items.split()]
    assert values.isin(range(1, 6)).all().all()
    scores[name + "_mean"] = values.mean(axis=1)
scores.to_csv(root / "data/Dataset.csv", index=False)
primary = scores.loc[passed].drop(columns=["resp_id", "primary_sample"])
primary.corr().to_csv(root / "analysis/construct-correlations.csv")

rows = []
for column, x in primary.items():
    rows.append([column.removesuffix("_mean"), len(x), x.mean(), x.std(),
                 x.skew(), x.kurt(), *stats.shapiro(x)])
pd.DataFrame(rows, columns="construct n mean sd skew excess_kurtosis shapiro_W shapiro_p".split()).to_csv(
    root / "data/construct-descriptives.csv", index=False)

rows = []
for prefix, question in [("use1_", "Tool (USE1)"), ("use5_", "Purpose (USE5)")]:
    counts = df.loc[passed].filter(regex="^" + prefix).sum().sort_values(ascending=False)
    for key, count in counts.items():
        label = dictionary.loc[key, "label_or_question"].split(": ", 1)[-1]
        rows.append([question, label, count, round(100 * count / len(primary), 1)])
pd.DataFrame(rows, columns=["question", "option", "n_selected", f"pct_of_{len(primary)}"]).to_csv(
    root / "data/tools-and-purposes.csv", index=False)

# Counts before complete-case screening come from the release README.
flow = [("collected", 355), ("valid", 336), ("robustness", len(df)), ("primary", len(primary))]
pd.DataFrame(flow, columns=["stage", "n"]).to_csv(root / "data/sample-flow.csv", index=False)
