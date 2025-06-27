import pandas as pd
from statsmodels.tsa.stattools import adfuller

# ------------------------------
# Load and Clean Data
# ------------------------------
df = pd.read_csv("C:/Users/kavy.uprariya/Desktop/Codes - Kavy/Assignment 1/YBAc1.csv")
df.columns = ['Ticker1', 'Ticker2', 'Description', 'Timestamp', 'Col5', 'Frequency', 
              'Open', 'High', 'Low', 'Close', 'Volume']

df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors='coerce')
df = df.dropna(subset=["Timestamp"])
df = df.sort_values("Timestamp")
df = df[(df["Timestamp"].dt.year >= 2023) & (df["Timestamp"].dt.year <= 2024)]
df.set_index("Timestamp", inplace=True)

# ------------------------------
# Run Augmented Dickey-Fuller Test
# ------------------------------
adf_result = adfuller(df["Close"].dropna())

# ------------------------------
# Display Results
# ------------------------------
print("ADF Statistic:      ", adf_result[0])
print("p-value:            ", adf_result[1])
print("Number of Lags:     ", adf_result[2])
print("Num of Observations:", adf_result[3])
print("Critical Values:")
for key, value in adf_result[4].items():
    print(f"   {key}: {value:.4f}")

# ------------------------------
# Interpretation
# ------------------------------
if adf_result[1] < 0.05:
    print("\n✅ The series is likely **stationary** (mean-reverting) at 5% significance.")
else:
    print("\n❌ The series is likely **non-stationary** (not mean-reverting).")
