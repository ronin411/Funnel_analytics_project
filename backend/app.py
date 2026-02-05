import pandas as pd
import matplotlib.pyplot as plt
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL not found in environment variables")

engine = create_engine(DATABASE_URL)



# Load data

df = pd.read_sql(
    "SELECT * FROM time_to_conversion_summary;",
    engine
)

print("Loaded rows:", len(df))
print("Columns:", df.columns.tolist())

# Create label column
df["label"] = df["source"] + " (" + df["device"] + ")"


# Create Combined Dashboard

fig, axes = plt.subplots(1, 3, figsize=(20, 6))


# Chart 1 — Conversion Rate

df["conversion_rate_pct"] = (
    df["purchasers"] / df["purchasers"].sum()
) * 100

df_conv = df.sort_values("conversion_rate_pct", ascending=False)

axes[0].bar(df_conv["label"], df_conv["conversion_rate_pct"])
axes[0].set_title("Conversion Rate by Source & Device")
axes[0].set_ylabel("%")
axes[0].tick_params(axis="x", rotation=45)


# Chart 2 — Purchasers

df_purch = df.sort_values("purchasers", ascending=False)

axes[1].bar(df_purch["label"], df_purch["purchasers"])
axes[1].set_title("Purchasers by Source & Device")
axes[1].set_ylabel("Users")
axes[1].tick_params(axis="x", rotation=45)


# Chart 3 — Median Time

df_time = df.sort_values("median_minutes_to_convert")

axes[2].bar(df_time["label"], df_time["median_minutes_to_convert"])
axes[2].set_title("Median Time to Conversion")
axes[2].set_ylabel("Minutes")
axes[2].tick_params(axis="x", rotation=45)


# Layout + Save

plt.tight_layout()

plt.savefig(
    "analysis/funnel_dashboard.png",
    dpi=300
)

plt.show()
