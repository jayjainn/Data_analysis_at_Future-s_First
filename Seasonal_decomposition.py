import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import STL

# ------------------------------
# Load Data
# ------------------------------
df = pd.read_csv("C:/Users/kavy.uprariya/Desktop/Codes - Kavy/Assignment 1/YBAc10.csv")
df.columns = ['Ticker1', 'Ticker2', 'Description', 'Timestamp', 'Col5', 'Frequency', 
              'Open', 'High', 'Low', 'Close', 'Volume']

# Convert Timestamp to datetime and sort
df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors='coerce')
df = df.dropna(subset=["Timestamp"])
df = df.sort_values("Timestamp")

# Filter data for years 2012 to 2015
df = df[(df["Timestamp"].dt.year >= 2023) & (df["Timestamp"].dt.year <= 2024)]

# Set timestamp as index
df.set_index("Timestamp", inplace=True)

# Resample to daily frequency (to apply STL)
daily_df = df.resample("D").agg({
    "Open": "mean",
    "Close": "mean",
    "Volume": "sum"
}).dropna()

# ------------------------------
# STL Decomposition Function
# ------------------------------
def decompose_and_plot(series, title):
    stl = STL(series, period=30)  # Assumes monthly seasonality in daily data
    result = stl.fit()

    result.plot()
    plt.suptitle(f"STL Decomposition of {title}", fontsize=14)
    plt.tight_layout()
    plt.show()

# ------------------------------
# Apply STL Decomposition
# ------------------------------
decompose_and_plot(daily_df["Open"], "Open Price")
decompose_and_plot(daily_df["Close"], "Close Price")
decompose_and_plot(daily_df["Volume"], "Volume")
