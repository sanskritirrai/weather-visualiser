import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("weather_data.csv")

df = df.rename(columns={
    "Formatted Date": "date",
    "Temperature (C)": "temp",
    "Humidity": "hum"
})

df["date"] = pd.to_datetime(df["date"], errors="coerce")

df = df.dropna(subset=["date", "temp", "hum"])

df.to_csv("weather_clean.csv", index=False)

plt.figure(figsize=(10,5))
plt.plot(df["date"], df["temp"])
plt.xlabel("Date")
plt.ylabel("Temp")
plt.title("Temperature Over Time")
plt.tight_layout()
plt.savefig("temp_plot.png")
plt.close()

plt.figure(figsize=(8,5))
plt.scatter(df["temp"], df["hum"])
plt.xlabel("Temp")
plt.ylabel("Humidity")
plt.title("Humidity vs Temp")
plt.tight_layout()
plt.savefig("hum_temp_plot.png")
plt.close()
