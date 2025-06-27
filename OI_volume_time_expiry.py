import pandas as pd
import matplotlib.pyplot as plt
from pandas.tseries.offsets import MonthEnd, Week

# ------------------------------
# Load Open Interest Data
# ------------------------------
oi_df = pd.read_csv("C:/Users/kavy.uprariya/Desktop/Codes - Kavy/Assignment 1/YBA OI.csv", skiprows=[0])
oi_df.rename(columns={oi_df.columns[0]: "Date", oi_df.columns[1]: "Open Interest"}, inplace=True)
oi_df["Date"] = pd.to_datetime(oi_df["Date"], errors='coerce')
oi_df["Open Interest"] = pd.to_numeric(oi_df["Open Interest"], errors='coerce')
oi_df = oi_df[["Date", "Open Interest"]].dropna()
oi_df = oi_df[(oi_df["Date"].dt.year >= 2012) & (oi_df["Date"].dt.year <= 2015)]
oi_df = oi_df.set_index("Date").resample("W").last().dropna().reset_index()

# ------------------------------
# Load Price & Volume Data
# ------------------------------
price_df = pd.read_csv("C:/Users/kavy.uprariya/Desktop/Codes - Kavy/Assignment 1/YBAc1.csv")
price_df["Date"] = pd.to_datetime(price_df["Date-Time"], errors='coerce').dt.tz_localize(None)
price_df = price_df[["Date", "Last", "Volume"]].rename(columns={"Last": "Price"}).dropna()
price_df = price_df[(price_df["Date"].dt.year >= 2012) & (price_df["Date"].dt.year <= 2015)]
price_df = price_df.set_index("Date").resample("W").last().dropna().reset_index()

# ------------------------------
# Merge and Calculate
# ------------------------------
merged = pd.merge(oi_df, price_df, on="Date", how="inner")
merged["OI Change (%)"] = merged["Open Interest"].pct_change() * 100
merged["Price Change (%)"] = merged["Price"].pct_change() * 100
merged["OI_Volume_Ratio"] = merged["Open Interest"] / merged["Volume"]
merged.replace([float('inf'), -float('inf')], pd.NA, inplace=True)
merged.dropna(inplace=True)

# ------------------------------
# Divergence Zone Identification
# ------------------------------
merged["Bullish Divergence"] = (merged["Price Change (%)"] < 0) & (merged["OI_Volume_Ratio"].pct_change() > 0)
merged["Bearish Divergence"] = (merged["Price Change (%)"] > 0) & (merged["OI_Volume_Ratio"].pct_change() < 0)

# ------------------------------
# Generate Expiry Dates (Last Thursday of each Month)
# ------------------------------
expiry_dates = pd.date_range(start=merged["Date"].min(), end=merged["Date"].max(), freq='M')
expiry_dates = [d - pd.offsets.Week(weekday=3) if (d - pd.offsets.Week(weekday=3)).month == d.month else d for d in expiry_dates]

# ------------------------------
# Plot
# ------------------------------
fig, axs = plt.subplots(2, 1, figsize=(15, 9), sharex=True)

# --- Subplot 1: Price + OI/Volume Ratio ---
axs[0].plot(merged["Date"], merged["Price"], label="Price", color='blue', linewidth=2)
axs[0].set_ylabel("Price")
axs[0].legend(loc="upper left")
ax2 = axs[0].twinx()
ax2.plot(merged["Date"], merged["OI_Volume_Ratio"], label="OI/Volume Ratio", color='red', linestyle='--', linewidth=2)
ax2.set_ylabel("OI/Volume Ratio")
ax2.legend(loc="upper right")
axs[0].set_title("Price vs OI/Volume Ratio with Divergence Zones and Expiry Markers")

# Highlight Divergence Zones
for i in range(len(merged)):
    if merged.iloc[i]["Bullish Divergence"]:
        axs[0].axvspan(merged.iloc[i]["Date"], merged.iloc[i]["Date"], color="lime", alpha=0.2)
    elif merged.iloc[i]["Bearish Divergence"]:
        axs[0].axvspan(merged.iloc[i]["Date"], merged.iloc[i]["Date"], color="red", alpha=0.15)

# Mark Expiry Dates
for expiry in expiry_dates:
    axs[0].axvline(expiry, color='black', linestyle=':', linewidth=1, alpha=0.4)

# --- Subplot 2: Raw Open Interest ---
axs[1].plot(merged["Date"], merged["Open Interest"], label="Open Interest", color='purple', linewidth=2)
axs[1].set_ylabel("Open Interest")
axs[1].set_title("Open Interest Trend")
axs[1].legend()
axs[1].grid(True)

# Mark Expiry Dates
for expiry in expiry_dates:
    axs[1].axvline(expiry, color='black', linestyle=':', linewidth=1, alpha=0.4)

plt.tight_layout()
plt.show()
