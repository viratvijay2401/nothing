import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime


api_key = ""  # ⚠ Replace with your real key if needed

url = "https://www.goldapi.io/api/XAU/USD"

headers = {
    "x-access-token": api_key,
    "Content-Type": "application/json"
}

# ===============================
# FETCH DATA
# ===============================

response = requests.get(url, headers=headers)

if response.status_code != 200:
    raise Exception("Failed to fetch data from GoldAPI")

data = response.json()

# ===============================
# CREATE DATAFRAME
# ===============================

gold_data = {
    "metal": data.get("metal"),
    "currency": data.get("currency"),
    "price": data.get("price"),
    "open_price": data.get("open_price"),
    "high_price": data.get("high_price"),
    "low_price": data.get("low_price"),
    "change": data.get("ch"),
    "change_percent": data.get("chp"),
    "timestamp": datetime.fromtimestamp(data.get("timestamp"))
}

df = pd.DataFrame([gold_data])

print("\nGold Price Data\n")
print(df)

# ===============================
# DATA ANALYTICS
# ===============================

analytics = {
    "Average Price": df["price"].mean(),
    "Price Range": df["high_price"].max() - df["low_price"].min(),
    "Price Change": df["change"].sum(),
    "Change %": df["change_percent"].mean()
}

analytics_df = pd.DataFrame(list(analytics.items()), columns=["Metric", "Value"])
print("\nAnalytics Summary\n")
print(analytics_df)

# ===============================
# DATA VISUALIZATION
# ===============================

plt.figure(figsize=(12, 8))

# 1️⃣ Price Comparison Bar Chart
plt.subplot(2, 2, 1)
plt.bar(
    ["Open", "High", "Low", "Current"],
    [
        df["open_price"][0],
        df["high_price"][0],
        df["low_price"][0],
        df["price"][0]
    ]
)
plt.title("Gold Price Comparison (USD)")

# 2️⃣ Price Change Bar
plt.subplot(2, 2, 2)
plt.bar(["Price Change"], [df["change"][0]])
plt.title("Gold Price Change")

# 3️⃣ Percentage Change
plt.subplot(2, 2, 3)
plt.bar(["Change %"], [df["change_percent"][0]])
plt.title("Gold Change Percentage")

# 4️⃣ Analytics Table as Text
plt.subplot(2, 2, 4)
plt.axis("off")
table_data = analytics_df.values
table = plt.table(
    cellText=table_data,
    colLabels=analytics_df.columns,
    loc="center"
)
table.scale(1, 1.5)
plt.title("Analytics Summary")

plt.tight_layout()
plt.show()
