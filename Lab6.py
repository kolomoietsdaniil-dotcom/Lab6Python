import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

district_base = ["Center","North","South"]
district = np.random.choice(district_base,size=180)
aqi_pm25 = np.random.uniform(1.0,200.0,size=180)
aqi_o3 = np.random.uniform(1.0,150.0,size=180)
date = pd.date_range(start="2026-01-01", periods=180)
pd.DataFrame({"district" : district, "aqi_pm25" : aqi_pm25, "aqi_o3" : aqi_o3, "date" :date}).to_csv("variant_19.csv", index=False)

df = pd.read_csv("variant_19.csv")
print(f"Avg for district:\n", df.groupby("district")[["aqi_pm25", "aqi_o3"]].mean())
print(f"Top 5 Days:\n", df.nlargest(5,"aqi_pm25"))
center_df = df[df["district"] == "Center"].copy()
center_df["rolling_pm25"] = center_df["aqi_pm25"].rolling(7).mean()
print(f"Rolling avg for Center\n", center_df)
percentile_90 = df["aqi_pm25"].quantile(0.9)
percentile_90_df = df[df["aqi_pm25"] > percentile_90].copy()
print(f"Higher that 90%:\n",percentile_90_df["district"].value_counts())

x = pd.to_datetime(center_df["date"])
y1 = center_df["aqi_pm25"]
y2 = center_df["rolling_pm25"]
plt.plot(x, y1, label="Everyday aqi_pm25")
plt.plot(x, y2, label="Rolling avg:")
plt.legend()
plt.title("PM25 in Center")
plt.show()  


df.boxplot(column="aqi_o3", by="district")
plt.title("Розподіл AQI O3 по районах")
plt.show()