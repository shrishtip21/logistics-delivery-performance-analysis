import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("logistics_data.csv")

print(df.head())
print(df.describe())

# Central tendency
print("Mean delivery time:", df["Delivery_Time_days"].mean())
print("Median delivery time:", df["Delivery_Time_days"].median())

# Correlation
print(df[["Shipment_Volume", "Distance_km",
          "Delivery_Time_days", "Transport_Cost_INR"]].corr())

# Group analysis
mode_summary = df.groupby("Transport_Mode").agg(
    Avg_Delivery_Days=("Delivery_Time_days", "mean"),
    Avg_Cost_INR=("Transport_Cost_INR", "mean"),
    On_Time_Rate=("On_Time", "mean")
)
print(mode_summary)

# Visualization
plt.scatter(df["Distance_km"], df["Delivery_Time_days"])
plt.xlabel("Distance (km)")
plt.ylabel("Delivery Time (days)")
plt.title("Distance vs Delivery Time")
plt.show()
