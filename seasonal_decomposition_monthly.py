import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import STL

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

# Resample to monthly frequency using mean of "Open"
monthly_open = df["Open"].resample("M").mean().dropna()
monthly_volume = df["Volume"].resample("M").mean().dropna()

# ------------------------------
# STL Decomposition Function
# ------------------------------
def decompose_and_plot(series, period, title):
    stl = STL(series, period=period)
    result = stl.fit()

    result.plot()
    plt.suptitle(f"STL Decomposition of {title}", fontsize=14)
    plt.tight_layout()
    plt.show()

# ------------------------------
# Apply STL Decomposition for Monthly Data
# ------------------------------
decompose_and_plot(monthly_open, period=12, title="Monthly Open Price")
decompose_and_plot(monthly_volume, period=12, title="Monthly Volume")
