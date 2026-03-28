"""
Weather Data Visualization Project

This project analyzes weather patterns in selected cities using Python,
pandas, matplotlib, and plotly.
"""
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

weather = pd.read_csv("weather.csv")

print(weather.head())
print(weather.info())
print(weather.describe())

city = "Blacksburg"
df = weather[weather["city"] == city].copy()
df.head()

temp_cols = [col for col in df.columns if "temp" in col]
df["avg_temp"] = df[temp_cols].mean(axis=1)

df[["year", "month", "avg_temp"]].head()

yearly_avg = df.groupby("year", as_index=False)["avg_temp"].mean()
yearly_avg.head()

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))
plt.plot(yearly_avg["year"], yearly_avg["avg_temp"], marker="o")
plt.title(f"Average Temperature Trend in {city}")
plt.xlabel("Year")
plt.ylabel("Average Temperature")
plt.grid(True)
plt.show()

top5 = yearly_avg.sort_values("avg_temp", ascending=False).head(5)
top5

colors = ["red" if year in top5["year"].values else "steelblue" for year in yearly_avg["year"]]

plt.figure(figsize=(12, 5))
plt.bar(yearly_avg["year"], yearly_avg["avg_temp"], color=colors)
plt.title(f"Average Temperature by Year in {city}")
plt.xlabel("Year")
plt.ylabel("Average Temperature")
plt.show()

plt.figure(figsize=(8, 5))
plt.hist(df["humidity"], bins=10, edgecolor="black")
plt.title(f"Humidity Distribution in {city}")
plt.xlabel("Humidity")
plt.ylabel("Count")
plt.show()

year = 2025
scatter_df = weather[(weather["city"].isin(["Anchorage", "Blacksburg"])) & (weather["year"] == year)]

plt.figure(figsize=(10, 5))

for c in ["Anchorage", "Blacksburg"]:
    sub = scatter_df[scatter_df["city"] == c]
    plt.scatter(sub["temp max"], sub["humidity"], label=c)

plt.title(f"Max Temperature vs Humidity ({year})")
plt.xlabel("Max Temperature")
plt.ylabel("Humidity")
plt.legend()
plt.show()

import plotly.express as px

fig = px.line(
    yearly_avg,
    x="year",
    y="avg_temp",
    title=f"Average Temperature Trend in {city}",
    markers=True
)
fig.show()