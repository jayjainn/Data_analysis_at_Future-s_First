import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load OI data
oi_df = pd.read_csv("C:/Users/kavy.uprariya/Desktop/Codes - Kavy/Assignment 1/YBA OI.csv", skiprows=[0])
oi_df.rename(columns={oi_df.columns[0]: "Date", oi_df.columns[1]: "Open Interest"}, inplace=True)
oi_df["Date"] = pd.to_datetime(oi_df["Date"], errors='coerce')
oi_df = oi_df.dropna(subset=["Date", "Open Interest"])

# Load Volume data
vol_df = pd.read_csv("C:/Users/kavy.uprariya/Desktop/Codes - Kavy/Assignment 1/YBAC1.csv")
vol_df["Date"] = pd.to_datetime(vol_df["Date-Time"], errors='coerce').dt.tz_localize(None)
vol_df = vol_df.dropna(subset=["Date", "Volume"])

# Merge and filter to 2012–2015
oi_df = oi_df.set_index("Date").resample("D").ffill()
vol_df = vol_df.set_index("Date").resample("D").sum()
merged = pd.merge(oi_df, vol_df, left_index=True, right_index=True, how="inner")
merged = merged.reset_index()
merged = merged[(merged["Date"] >= "2012-01-01") & (merged["Date"] <= "2015-12-31")]

# Compute OI/Volume Ratio
merged["OI/Volume"] = merged["Open Interest"] / merged["Volume"]
merged = merged.replace([np.inf, -np.inf], np.nan).dropna(subset=["OI/Volume"])

# Extract day and month
merged["Day"] = merged["Date"].dt.day
merged["Month"] = merged["Date"].dt.month

# Pivot for heatmap
heatmap_data = merged.groupby(["Day", "Month"])["OI/Volume"].mean().unstack()

# Clip outliers for better color scaling
vmin, vmax = np.percentile(heatmap_data.dropna().values.flatten(), [5, 95])
heatmap_data_clipped = heatmap_data.clip(lower=vmin, upper=vmax)

# Plot
plt.figure(figsize=(14, 8))
sns.heatmap(
    heatmap_data_clipped,
    cmap="RdBu_r",
    linewidths=0.5,
    linecolor='gray',
    cbar_kws={'label': 'Avg OI/Volume Ratio'},
    xticklabels=[
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ],
    yticklabels=5
)

plt.title("Heatmap of Avg OI/Volume Ratio (2012–2015)")
plt.xlabel("Month of Year")
plt.ylabel("Day of Month")
plt.tight_layout()
plt.show()
