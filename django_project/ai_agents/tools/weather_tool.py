from langchain.tools import tool
import requests
import os

@tool("weather_tool", return_direct=True)
def weather_tool(city: str) -> str:
    """
    Fetch current weather data for a given city using the OpenWeatherMap API.

    Args:
        city (str): City name (e.g., "London")

    Returns:
        str: Formatted weather info or error message
    """

    api_key = os.getenv("OPENWEATHER_API_KEY")  
    if not api_key:
        return "Weather API key not found. Please set OPENWEATHER_API_KEY environment variable."

    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        data = response.json()

        if data.get("cod") != 200:
            return f"City not found or API error: {data.get('message', 'Unknown error')}"

        temp = data["main"]["temp"]
        condition = data["weather"][0]["description"].capitalize()
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]

        return f"Weather in {city}: {condition}, {temp}°C, Humidity {humidity}%, Wind {wind} m/s."
    except Exception as e:
        return f"Weather lookup failed: {e}"
