"""Summary tables and charts from data/processed/technologies.csv. Descriptive only; no causal claims."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
out = ROOT / "output"
out.mkdir(exist_ok=True)
df = pd.read_csv(ROOT / "data" / "processed" / "technologies.csv", encoding="utf-8-sig")
mil = df[df["Military scope"] == "Yes"]

df["Outcome"].value_counts().rename_axis("Outcome").to_csv(out / "outcome_counts.csv")
pd.crosstab(df["Category"], df["Presence in India"]).to_csv(out / "category_by_presence.csv")
pd.crosstab(mil["Category"], mil["Presence in India"]).to_csv(out / "military_category_by_presence.csv")
df.groupby("Outcome")[["Lag min (yrs)", "Lag max (yrs)"]].describe().to_csv(out / "lag_by_outcome.csv")

ct = pd.crosstab(df["Category"], df["Presence in India"])
ct.plot(kind="barh", stacked=True, figsize=(8, 4.5))
plt.xlabel("Number of technologies"); plt.title("Presence in India by category (Habib ch. 3)")
plt.tight_layout(); plt.savefig(out / "presence_by_category.png", dpi=150); plt.close()

lag = df.dropna(subset=["Lag min (yrs)"]).sort_values("Lag min (yrs)")
plt.figure(figsize=(8, 7))
plt.barh(lag["Technology"], lag["Lag min (yrs)"])
plt.xlabel("Years from first notice elsewhere to first Indian evidence (min); negative = India first")
plt.title("Coarse lags (dates of first notice, not adoption)")
plt.tight_layout(); plt.savefig(out / "lags.png", dpi=150); plt.close()
print("Wrote tables and charts to output/")
