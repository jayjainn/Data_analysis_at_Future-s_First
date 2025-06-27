import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------
# Load Data
# ------------------------------
df = pd.read_csv("C:/Users/kavy.uprariya/Desktop/Codes - Kavy/Assignment 1/YBAc7.csv")
df.columns = ['Ticker1', 'Ticker2', 'Description', 'Timestamp', 'Col5', 'Frequency', 
              'Open', 'High', 'Low', 'Close', 'Volume']

# Convert Timestamp to datetime and drop invalid rows
df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors='coerce')
df = df.dropna(subset=["Timestamp"])
df = df.sort_values("Timestamp")

# Filter data for years 2012 to 2015
df = df[(df["Timestamp"].dt.year >= 2012) & (df["Timestamp"].dt.year <= 2015)]

# Set timestamp as index
df.set_index("Timestamp", inplace=True)

# ------------------------------
# Extract Month and Day Info
# ------------------------------
df["Month"] = df.index.month
df["Day"] = df.index.day

# Pivot: Average Open Price by Day and Month
heatmap_data = df.pivot_table(values="Open", index="Month", columns="Day", aggfunc="mean")

# Sort by calendar order (just in case)
heatmap_data = heatmap_data.sort_index()

# ------------------------------
# Plot Heatmap
# ------------------------------
plt.figure(figsize=(16, 6))
sns.heatmap(
    heatmap_data, 
    cmap="coolwarm",      # Try "viridis", "plasma", or "rocket" for alternatives
    linewidths=0.5, 
    linecolor='gray'
)
plt.title("Average Open Price by Day and Month (2012–2015)", fontsize=14)
plt.xlabel("Day of Month")
plt.ylabel("Month")
plt.tight_layout()
plt.show()
