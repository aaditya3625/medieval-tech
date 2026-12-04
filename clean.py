"""Read data/raw/habib_ch3_coded.csv, recompute lags and presence label, validate, write data/processed/technologies.csv."""
import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "habib_ch3_coded.csv"
OUT = ROOT / "data" / "processed" / "technologies.csv"

OUTCOMES = {"Adopted", "Adapted or improved", "Indigenous innovation", "Partial or slow",
            "Retained older tech", "Substituted", "Not adopted", "Introduced by invaders"}
PRESENCE = {"Not adopted": "Absent", "Partial or slow": "Partial", "Substituted": "Substituted"}

df = pd.read_csv(RAW, encoding="utf-8-sig")
for c in ["Year elsewhere", "India: first (yr)", "India: latest alt. (yr)"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")

bad = set(df["Outcome"]) - OUTCOMES
if bad:
    sys.exit(f"Unknown outcome labels: {bad}")
if df["ID"].duplicated().any() or len(df) != 45:
    sys.exit("ID problem: duplicates or row count is not 45")

df["Lag min (yrs)"] = df["India: first (yr)"] - df["Year elsewhere"]
alt = df["India: latest alt. (yr)"] - df["Year elsewhere"]
df["Lag max (yrs)"] = alt.fillna(df["Lag min (yrs)"])
df["Presence in India"] = df["Outcome"].map(PRESENCE).fillna("Present")

OUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT, index=False, encoding="utf-8-sig")
print(f"Wrote {OUT.relative_to(ROOT)}: {len(df)} rows, {int((df['Military scope']=='Yes').sum())} military")
