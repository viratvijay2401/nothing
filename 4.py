import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import time

# 🔑 Your OpenWeather API key
API_KEY = "bdd03ba3a8450f43f0faa54112df4ef7"6

# 🌍 List of cities to analyze automatically
cities = ["Chennai", "Bangalore", "Mumbai", "Delhi", "Kolkata", "Hyderabad","NewYork","London","Tokyo","Sydney","Paris","Berlin"]

def fetch_weather(city):
    """Fetch real-time weather for a given city."""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        print(f"❌ {city}: City not found or invalid API key.")
        return None
    
    return {
        "City": city,
        "Temperature (°C)": data["main"]["temp"],
        "Feels Like (°C)": data["main"]["feels_like"],
        "Humidity (%)": data["main"]["humidity"],
        "Pressure (hPa)": data["main"]["pressure"],
        "Wind Speed (m/s)": data["wind"]["speed"],
        "Weather": data["weather"][0]["description"].capitalize(),
        "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def plot_weather(df):
    """Plot bar chart for temperature, humidity, and wind speed."""
    plt.figure(figsize=(10, 5))
    plt.bar(df["City"], df["Temperature (°C)"], label="Temperature (°C)")
    plt.bar(df["City"], df["Humidity (%)"], label="Humidity (%)", alpha=0.6)
    plt.bar(df["City"], df["Wind Speed (m/s)"], label="Wind Speed (m/s)", alpha=0.6)
    plt.title(f"🌍 Real-Time Weather Data ({datetime.now().strftime('%H:%M:%S')})")
    plt.xlabel("City")
    plt.ylabel("Value")
    plt.legend()
    plt.tight_layout()
    plt.show()

while True:
    print("\nFetching latest weather data... 🌦️")
    
    # Fetch data for all cities
    weather_data = []
    for city in cities:
        data = fetch_weather(city)
        if data:
            weather_data.append(data)
        time.sleep(1)  # small delay to avoid hitting rate limits

    # Convert to DataFrame
    df = pd.DataFrame(weather_data)
    print("\n🌍 Real-Time Weather Summary:\n", df[["City", "Temperature (°C)", "Humidity (%)", "Wind Speed (m/s)", "Weather"]].to_string(index=False))

    # Plot live bar chart
    plot_weather(df)

    # 🕒 Refresh automatically every 2 minutes
    print("\n⏳ Refreshing in 120 seconds...")
    time.sleep(120)