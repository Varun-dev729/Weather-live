import requests

def get_weather(city, api_key):
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric'
    }

    response = requests.get(base_url, params=params)
    data = response.json()

    if response.status_code == 200:
        print(f"\n📍 Weather in {data['name']} ({data['sys']['country']}):")
        print(f"🌡️ Temperature: {data['main']['temp']}°C")
        print(f"🌀 Weather: {data['weather'][0]['description'].title()}")
        print(f"💧 Humidity: {data['main']['humidity']}%")
        print(f"🌬️ Wind Speed: {data['wind']['speed']} m/s")
    else:
        print("❌ City not found or API error. Please check your input or API key.")

if __name__ == "__main__":
    print("🌦️ Welcome to the Weather App 🌍")
    city = input("Enter city name: ")
    api_key = "d1455dc752d3ab184fba65c3a3129202"  # 🔴 Paste your real API key here
    get_weather(city, api_key)
