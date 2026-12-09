# 1. Data audit, cleaning and SRM

## Load and inspect
```python
import pandas as pd
from scipy.stats import chisquare
df = pd.read_csv("ab_data.csv")
print(df.shape, df.dtypes, df.isna().sum())
print(df.drop(columns="converted").head())
print(df.duplicated().sum(), df.user_id.nunique())
print(pd.crosstab(df.group, df.landing_page))
print(df.timestamp.min(), df.timestamp.max())
print(df.converted.unique())
```

The dataset has 294,478 rows, five columns (user_id, timestamp, group, landing_page, converted), 290,584 unique users, 3,894 records beyond the first per user, zero exact duplicate rows and no missing values. The converted field is binary. Dates span January 2–24, 2017 (about 22 days). Timestamp is initially a string; parse before ordering. No group conversion rates are inspected at this stage.

| Assigned group | Old page | New page |
|---|---:|---:|
| control | 145274 | 1928 |
| treatment | 1965 | 145311 |

There are 3,893 assignment/page mismatches (about 1.32% of rows). Similar mismatch counts do not establish that excluding them is unbiased.

## Compare cleaning strategies
```python
df["timestamp"] = pd.to_datetime(df["timestamp"])
matched = df[((df.group == "control") & (df.landing_page == "old_page")) |
             ((df.group == "treatment") & (df.landing_page == "new_page"))]
print(len(matched), matched.user_id.nunique())
print(matched.group.value_counts())
print(matched[matched.user_id.duplicated(keep=False)])
audit = df.groupby("user_id").agg(rows=("group","size"),
    groups=("group","nunique"), pages=("landing_page","nunique"))
print(audit[audit.rows > 1].groupby(["groups","pages"]).size())
```
Filtering mismatched rows leaves 290,585 rows and 290,584 users. Keep this as a second dataset to check later whether our cleaning choice changes the result. It still needs one row per user. Keeping only the latest row could discard an earlier conversion. If the outcome is any conversion during the observed window, MAX is appropriate; verify the metric definition when original documentation is available.

## Primary approach: approximate ITT
Use the first recorded group as our best guess of the original group. Count a user as converted if any of their rows shows a conversion. True ITT requires reliable original assignment and complete outcome measurement; these are not independently verified. We mark users who appear in both groups instead of removing them.

```python
itt = (df.sort_values("timestamp", kind="stable")
       .groupby("user_id", as_index=False)
       .agg(group=("group","first"), converted=("converted","max"),
            unique_groups=("group","nunique"),
            unique_pages=("landing_page","nunique")))
counts = itt.group.value_counts().reindex(["control","treatment"])
print(counts)
```

Rechecked counts: control 145,294; treatment 145,290. Total 290,584. This is a reconstructed user-level population, not proof that the earliest event is the true randomization record.

## SRM check
```python
expected = [len(itt)/2]*2
stat, p = chisquare(counts, f_exp=expected)
print(stat, p)
```

Expected counts: 145,292 per arm. Chi-square = 0.00005506; p = 0.9940795. Using our example SRM threshold of 0.001, we do not find evidence of a mismatch in group sizes. This does not explain why users saw the wrong page or prove random assignment worked.

Next: [Reconstruct the experiment design](02-experiment-design.md).

[Run the Python code in the Jupyter notebook](landing-page-ab-test.ipynb).
