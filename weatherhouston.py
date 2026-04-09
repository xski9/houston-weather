import requests
from datetime import datetime

# Updated API URL with Houston local time
API_URL = (
    "https://api.open-meteo.com/v1/forecast?"
    "latitude=29.7633&longitude=-95.3633"
    "&daily=temperature_2m_max,temperature_2m_min,sunrise,sunset"
    "&hourly=temperature_2m,relative_humidity_2m,rain,snowfall,"
    "precipitation_probability,precipitation,temperature_80m,"
    "temperature_120m,temperature_180m,wind_speed_10m,wind_speed_80m,"
    "wind_speed_120m,wind_speed_180m,wind_direction_120m,"
    "wind_gusts_10m,wind_direction_180m,wind_direction_80m,"
    "wind_direction_10m"
    "&current=temperature_2m,is_day,rain,snowfall,wind_speed_10m"
    "&timezone=America/Chicago"
)

def fetch_weather():
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print("Error fetching weather data:", e)
        return None

def format_time(ts):
    return datetime.fromisoformat(ts).strftime("%Y-%m-%d %H:%M")

def display_current(data):
    curr = data.get("current_weather", {})
    if not curr:
        print("No current weather found.")
        return

    print("=== Current Weather ===")
    print(f"🌡️ Temperature: {curr['temperature_2m']} °C")
    print(f"☀️ Day/Night: {'Day' if curr['is_day'] == 1 else 'Night'}")
    print(f"🌧️ Rain: {curr['rain']} mm")
    print(f"❄️ Snow: {curr['snowfall']} mm")
    print(f"💨 Wind: {curr['wind_speed_10m']} m/s")

def display_daily(data):
    daily = data.get("daily", {})
    if not daily:
        print("No daily forecast found.")
        return

    print("\n=== Daily Forecast ===")
    for idx, date in enumerate(daily["time"]):
        max_t = daily["temperature_2m_max"][idx]
        min_t = daily["temperature_2m_min"][idx]
        sunrise = format_time(daily["sunrise"][idx])
        sunset = format_time(daily["sunset"][idx])
        print(f"{date} | High: {max_t}°C, Low: {min_t}°C")
        print(f"  🌅 Sunrise: {sunrise}, 🌇 Sunset: {sunset}")

def display_hourly(data, hours=12):
    hourly = data.get("hourly", {})
    if not hourly:
        print("No hourly data found.")
        return

    print(f"\n=== Next {hours} Hourly Forecast ===")
    for i in range(hours):
        t = format_time(hourly["time"][i])
        temp = hourly["temperature_2m"][i]
        rain = hourly["rain"][i]
        rh = hourly["relative_humidity_2m"][i]
        wind = hourly["wind_speed_10m"][i]
        print(f"{t} | 🌡️ {temp}°C | 🌧️ Rain: {rain} mm | 💧 RH: {rh}% | 💨 Wind: {wind} m/s")

def main():
    data = fetch_weather()
    if not data:
        return

    display_current(data)
    display_daily(data)
    display_hourly(data, hours=12)

if __name__ == "__main__":
    main()
