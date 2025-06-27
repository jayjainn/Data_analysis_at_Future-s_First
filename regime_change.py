import pandas as pd
import ruptures as rpt
import matplotlib.pyplot as plt

# Load your data (e.g., closing price from 2012–2015)
df = pd.read_csv("YBAc12.csv", header=None)
df.columns = ["Ticker1", "Ticker2", "Type", "Timestamp", "Unknown", "Freq", "Open", "High", "Low", "Close", "Volume"]
df["Timestamp"] = pd.to_datetime(df["Timestamp"])
df = df[(df["Timestamp"] >= "2023-01-01") & (df["Timestamp"] <= "2024-12-31")]

# Use 'Close' or log returns as series
series = df["Close"].astype(float).values

# Apply the Bai-Perron equivalent: 'ruptures' Pelt algorithm with linear cost
model = "l2"
algo = rpt.Pelt(model=model).fit(series)
breaks = algo.predict(pen=10)  # The penalty controls sensitivity

# Plot result
rpt.display(series, breaks)
plt.title("Regime Change Detection (Bai-Perron Style)")
plt.xlabel("Time")
plt.ylabel("Close Price")
plt.show()
