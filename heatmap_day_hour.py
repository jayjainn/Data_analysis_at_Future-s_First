import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------
# Load Data
# ------------------------------
df = pd.read_csv("C:/Users/kavy.uprariya/Desktop/Codes - Kavy/Assignment 1/YBAc10.csv")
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
# Extract Day and Hour Info
# ------------------------------
df["DayOfWeek"] = df.index.day_name()
df["Hour"] = df.index.hour

# Create pivot table for heatmap (mean Volume)
heatmap_data = df.pivot_table(values="Volume", index="DayOfWeek", columns="Hour", aggfunc="mean")

# Reorder days for consistent display
ordered_days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
heatmap_data = heatmap_data.reindex(ordered_days)

# ------------------------------
# Plot Heatmap
# ------------------------------
plt.figure(figsize=(14, 6))
sns.heatmap(heatmap_data, cmap="YlGnBu", linewidths=0.5, linecolor="gray")
plt.title("Average Volume by Day of Week and Hour", fontsize=14)
plt.xlabel("Hour of Day")
plt.ylabel("Day of Week")
plt.tight_layout()
plt.show()
