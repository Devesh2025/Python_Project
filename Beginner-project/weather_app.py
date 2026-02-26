#!/usr/bin/env python3
"""
Weather App (API)
Fetch and display weather information using OpenWeatherMap API
Note: Requires API key from openweathermap.org (free tier available)
"""

import json
import urllib.request
import urllib.parse
from datetime import datetime

class WeatherApp:
    def __init__(self, api_key=None):
        self.api_key = api_key or "YOUR_API_KEY_HERE"
        self.base_url = "http://api.openweathermap.org/data/2.5"
    
    def get_weather(self, city):
        """Fetch current weather for a city"""
        try:
            # Build URL
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'  # Use Celsius
            }
            url = f"{self.base_url}/weather?{urllib.parse.urlencode(params)}"
            
            # Make request
            with urllib.request.urlopen(url) as response:
                data = json.loads(response.read().decode())
                return self.parse_weather_data(data)
        
        except urllib.error.HTTPError as e:
            if e.code == 401:
                return {"error": "Invalid API key. Please set your API key."}
            elif e.code == 404:
                return {"error": f"City '{city}' not found."}
            else:
                return {"error": f"HTTP Error: {e.code}"}
        except Exception as e:
            return {"error": f"Error: {str(e)}"}
    
    def get_forecast(self, city, days=5):
        """Fetch weather forecast for a city"""
        try:
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric',
                'cnt': days * 8  # 8 forecasts per day (3-hour intervals)
            }
            url = f"{self.base_url}/forecast?{urllib.parse.urlencode(params)}"
            
            with urllib.request.urlopen(url) as response:
                data = json.loads(response.read().decode())
                return self.parse_forecast_data(data, days)
        
        except Exception as e:
            return {"error": f"Error: {str(e)}"}
    
    def parse_weather_data(self, data):
        """Parse weather API response"""
        return {
            'city': data['name'],
            'country': data['sys']['country'],
            'temperature': data['main']['temp'],
            'feels_like': data['main']['feels_like'],
            'temp_min': data['main']['temp_min'],
            'temp_max': data['main']['temp_max'],
            'humidity': data['main']['humidity'],
            'pressure': data['main']['pressure'],
            'description': data['weather'][0]['description'],
            'main': data['weather'][0]['main'],
            'wind_speed': data['wind']['speed'],
            'wind_deg': data['wind'].get('deg', 0),
            'clouds': data['clouds']['all'],
            'visibility': data.get('visibility', 0) / 1000,  # Convert to km
            'sunrise': datetime.fromtimestamp(data['sys']['sunrise']),
            'sunset': datetime.fromtimestamp(data['sys']['sunset'])
        }
    
    def parse_forecast_data(self, data, days):
        """Parse forecast API response"""
        forecasts = []
        city = data['city']['name']
        
        # Group by day
        daily_forecasts = {}
        for item in data['list']:
            date = datetime.fromtimestamp(item['dt']).date()
            if date not in daily_forecasts:
                daily_forecasts[date] = []
            daily_forecasts[date].append(item)
        
        # Get summary for each day
        for date, items in list(daily_forecasts.items())[:days]:
            temps = [item['main']['temp'] for item in items]
            forecasts.append({
                'date': date,
                'temp_min': min(temps),
                'temp_max': max(temps),
                'description': items[0]['weather'][0]['description'],
                'humidity': items[0]['main']['humidity'],
                'wind_speed': items[0]['wind']['speed']
            })
        
        return {'city': city, 'forecasts': forecasts}

def display_weather(weather):
    """Display current weather information"""
    if 'error' in weather:
        print(f"\n❌ {weather['error']}")
        return
    
    print("\n" + "=" * 60)
    print(f"       CURRENT WEATHER - {weather['city']}, {weather['country']}")
    print("=" * 60)
    
    # Weather emoji
    weather_emoji = {
        'Clear': '☀️',
        'Clouds': '☁️',
        'Rain': '🌧️',
        'Snow': '❄️',
        'Thunderstorm': '⛈️',
        'Drizzle': '🌦️',
        'Mist': '🌫️',
        'Fog': '🌫️'
    }
    emoji = weather_emoji.get(weather['main'], '🌤️')
    
    print(f"\n{emoji}  {weather['description'].title()}")
    print(f"\n🌡️  Temperature: {weather['temperature']:.1f}°C")
    print(f"   Feels like: {weather['feels_like']:.1f}°C")
    print(f"   Min: {weather['temp_min']:.1f}°C | Max: {weather['temp_max']:.1f}°C")
    
    print(f"\n💧 Humidity: {weather['humidity']}%")
    print(f"🌬️  Wind: {weather['wind_speed']:.1f} m/s")
    print(f"☁️  Clouds: {weather['clouds']}%")
    print(f"👁️  Visibility: {weather['visibility']:.1f} km")
    print(f"🔽 Pressure: {weather['pressure']} hPa")
    
    print(f"\n🌅 Sunrise: {weather['sunrise'].strftime('%I:%M %p')}")
    print(f"🌇 Sunset:  {weather['sunset'].strftime('%I:%M %p')}")
    
    print("=" * 60)

def display_forecast(forecast_data):
    """Display weather forecast"""
    if 'error' in forecast_data:
        print(f"\n❌ {forecast_data['error']}")
        return
    
    print("\n" + "=" * 60)
    print(f"       {len(forecast_data['forecasts'])}-DAY FORECAST - {forecast_data['city']}")
    print("=" * 60)
    
    for forecast in forecast_data['forecasts']:
        date_str = forecast['date'].strftime('%A, %b %d')
        print(f"\n📅 {date_str}")
        print(f"   {forecast['description'].title()}")
        print(f"   🌡️  {forecast['temp_min']:.1f}°C - {forecast['temp_max']:.1f}°C")
        print(f"   💧 {forecast['humidity']}% | 🌬️  {forecast['wind_speed']:.1f} m/s")
    
    print("\n" + "=" * 60)

def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def get_weather_demo():
    """Display demo weather data when API key is not set"""
    print("\n" + "=" * 60)
    print("              DEMO MODE - SAMPLE DATA")
    print("=" * 60)
    print("\n⚠️  API key not configured!")
    print("\nTo use real weather data:")
    print("1. Get free API key from https://openweathermap.org/api")
    print("2. Set API_KEY variable in the script or as environment variable")
    print("\nShowing sample data for demonstration...")
    
    sample_weather = {
        'city': 'London',
        'country': 'GB',
        'temperature': 15.5,
        'feels_like': 14.2,
        'temp_min': 13.0,
        'temp_max': 17.0,
        'humidity': 72,
        'pressure': 1013,
        'description': 'partly cloudy',
        'main': 'Clouds',
        'wind_speed': 4.5,
        'wind_deg': 180,
        'clouds': 40,
        'visibility': 10.0,
        'sunrise': datetime.now().replace(hour=6, minute=30),
        'sunset': datetime.now().replace(hour=19, minute=45)
    }
    
    display_weather(sample_weather)

def main():
    print("=" * 60)
    print("                 WEATHER APP")
    print("=" * 60)
    
    # Check if API key is set
    import os
    api_key = os.environ.get('OPENWEATHER_API_KEY', 'YOUR_API_KEY_HERE')
    
    weather_app = WeatherApp(api_key)
    
    # Check if using demo mode
    demo_mode = api_key == 'YOUR_API_KEY_HERE'
    
    if demo_mode:
        print("\n⚠️  Running in DEMO MODE")
        print("Set OPENWEATHER_API_KEY environment variable for real data")
    
    while True:
        print("\n" + "=" * 60)
        print("Options:")
        print("1. Get current weather")
        print("2. Get weather forecast")
        print("3. Compare multiple cities")
        print("4. Setup API key")
        print("5. Exit")
        print("=" * 60)
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == '1':
            if demo_mode:
                get_weather_demo()
            else:
                city = input("\nEnter city name: ").strip()
                if city:
                    print("\n⏳ Fetching weather data...")
                    weather = weather_app.get_weather(city)
                    display_weather(weather)
        
        elif choice == '2':
            if demo_mode:
                print("\n⚠️  Forecast requires API key. Please setup API key first.")
            else:
                city = input("\nEnter city name: ").strip()
                if city:
                    try:
                        days = int(input("Number of days (1-5): "))
                        if 1 <= days <= 5:
                            print("\n⏳ Fetching forecast data...")
                            forecast = weather_app.get_forecast(city, days)
                            display_forecast(forecast)
                        else:
                            print("\nPlease enter a number between 1 and 5!")
                    except ValueError:
                        print("\nPlease enter a valid number!")
        
        elif choice == '3':
            if demo_mode:
                print("\n⚠️  This feature requires API key. Please setup API key first.")
            else:
                print("\nEnter city names (comma-separated):")
                cities_input = input("Cities: ").strip()
                cities = [c.strip() for c in cities_input.split(',') if c.strip()]
                
                if cities:
                    print("\n" + "=" * 60)
                    print("         WEATHER COMPARISON")
                    print("=" * 60)
                    
                    for city in cities:
                        weather = weather_app.get_weather(city)
                        if 'error' not in weather:
                            print(f"\n📍 {weather['city']}, {weather['country']}")
                            print(f"   {weather['description'].title()}")
                            print(f"   🌡️  {weather['temperature']:.1f}°C")
                            print(f"   💧 {weather['humidity']}%")
                        else:
                            print(f"\n❌ {city}: {weather['error']}")
                    
                    print("=" * 60)
        
        elif choice == '4':
            print("\n" + "=" * 60)
            print("              API KEY SETUP")
            print("=" * 60)
            print("\nTo get weather data, you need an API key from:")
            print("https://openweathermap.org/api")
            print("\nSteps:")
            print("1. Sign up for free account")
            print("2. Generate API key")
            print("3. Set environment variable:")
            print("   export OPENWEATHER_API_KEY='your_key_here'")
            print("\nOr modify the script to include your API key directly.")
            print("=" * 60)
        
        elif choice == '5':
            print("\nStay weather-aware! 🌤️")
            break
        
        else:
            print("Invalid choice. Please select 1-5.")

if __name__ == "__main__":
    main()
