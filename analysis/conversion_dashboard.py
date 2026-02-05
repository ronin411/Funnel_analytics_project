import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
import os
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

df["label"] = df["source"] + " (" + df["device"] + ")"

# Chart 1 — Conversion Rate

df["conversion_rate_pct"] = (
    df["purchasers"] / df["purchasers"].sum()
) * 100

df_conv = df.sort_values("conversion_rate_pct", ascending=False)

plt.figure(figsize=(10, 6))
plt.bar(df_conv["label"], df_conv["conversion_rate_pct"])
plt.title("Conversion Rate by Source & Device")
plt.ylabel("Conversion Rate (%)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(
    "project_2_data/analysis/conversion_rate.png",
    dpi=300
)

plt.show()


# Chart 2 — Purchasers

df_purch = df.sort_values("purchasers", ascending=False)

plt.figure(figsize=(10, 6))
plt.bar(df_purch["label"], df_purch["purchasers"])
plt.title("Purchasers by Source & Device")
plt.ylabel("Users")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(
    "project_2_data/analysis/purchasers_volume.png",
    dpi=300
)

plt.show()


# Chart 3 — Median Time

df_time = df.sort_values("median_minutes_to_convert")

plt.figure(figsize=(10, 6))
plt.bar(df_time["label"], df_time["median_minutes_to_convert"])
plt.title("Median Time to Conversion")
plt.ylabel("Minutes")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(
    "project_2_data/analysis/median_time_to_conversion.png",
    dpi=300
)

plt.show()
