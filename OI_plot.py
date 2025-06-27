import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------
# Load OI Data
# ------------------------------
oi_df = pd.read_csv("C:/Users/kavy.uprariya/Desktop/Codes - Kavy/Assignment 1/YBA OI.csv", skiprows=[0])
oi_df.rename(columns={oi_df.columns[0]: "Date", oi_df.columns[1]: "Open Interest"}, inplace=True)
oi_df["Date"] = pd.to_datetime(oi_df["Date"], errors='coerce')
oi_df["Open Interest"] = pd.to_numeric(oi_df["Open Interest"], errors='coerce')
oi_df = oi_df.dropna()
oi_df = oi_df.set_index("Date").sort_index()

# ------------------------------
# Load Event Dates (example: FOMC, CPI)
# ------------------------------
event_dates = [
    "2013-06-19", "2014-01-29", "2015-09-17", "2015-06-08"  # Replace with actual macro event dates
]
event_dates = pd.to_datetime(event_dates)

# ------------------------------
# Plot OI Trend Around Events
# ------------------------------
window = 10  # days before and after

for event_date in event_dates:
    start = event_date - pd.Timedelta(days=window)
    end = event_date + pd.Timedelta(days=window)
    subset = oi_df.loc[start:end]

    plt.figure(figsize=(10, 4))
    plt.plot(subset.index, subset["Open Interest"], label="Open Interest", color="darkblue")
    plt.axvline(event_date, color='red', linestyle='--', label=f"Event: {event_date.date()}")
    plt.title(f"OI Trend around Macro Event ({event_date.date()})")
    plt.xlabel("Date")
    plt.ylabel("Open Interest")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()
