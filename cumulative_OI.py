import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------
# Load and Prepare OI Data
# ------------------------------
oi_df = pd.read_csv("C:/Users/kavy.uprariya/Desktop/Codes - Kavy/Assignment 1/YBA OI.csv", skiprows=[0])
oi_df.rename(columns={oi_df.columns[0]: "Date", oi_df.columns[1]: "Open Interest"}, inplace=True)
oi_df["Date"] = pd.to_datetime(oi_df["Date"], errors='coerce')
oi_df["Open Interest"] = pd.to_numeric(oi_df["Open Interest"], errors='coerce')
oi_df = oi_df[["Date", "Open Interest"]].dropna()
oi_df = oi_df[(oi_df["Date"].dt.year >= 2012) & (oi_df["Date"].dt.year <= 2015)]

# Resample weekly
oi_df = oi_df.set_index("Date").resample("W").last().dropna().reset_index()

# ------------------------------
# Compute OI Flow and Cumulative OI Flow
# ------------------------------
oi_df["OI Flow"] = oi_df["Open Interest"].diff().fillna(0)
oi_df["Cumulative OI Flow"] = oi_df["OI Flow"].cumsum()

# ------------------------------
# Plot
# ------------------------------
plt.figure(figsize=(14, 6))

# Plot Cumulative OI Flow
plt.plot(oi_df["Date"], oi_df["Cumulative OI Flow"], color='darkblue', label="Cumulative OI Flow", linewidth=2)

# Optional: highlight 0 line
plt.axhline(0, color='gray', linestyle='--', linewidth=1)

plt.title("Cumulative OI Flow (Weekly) – Trend Confirmation or Reversal")
plt.xlabel("Date")
plt.ylabel("Cumulative OI Flow")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
