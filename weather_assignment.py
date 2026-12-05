
import requests
import json

# Weather API URL
url = "https://wttr.in/Dhaka?format=j1"

try:
    # Send GET request to the API
    response = requests.get(url, timeout=10)

    # Check response status
    response.raise_for_status()

    # Retrieve and process JSON data
    weather_data = response.json()

    # Extract required information
    city = weather_data["nearest_area"][0]["areaName"][0]["value"]

    current_weather = weather_data["current_condition"][0]

    temperature = current_weather["temp_C"]
    description = current_weather["weatherDesc"][0]["value"]
    humidity = current_weather["humidity"]
    wind_speed = current_weather["windspeedKmph"]

    # Display weather information
    print("\nWeather Information")
    print("--------------------------")
    print("City:", city)
    print("Temperature:", temperature + "°C")
    print("Weather:", description)
    print("Humidity:", humidity + "%")
    print("Wind Speed:", wind_speed + " km/h")

except requests.exceptions.RequestException as e:
    print("Error connecting to Weather API:", e)

except (KeyError, IndexError, TypeError, ValueError) as e:
    print("Error processing weather data:", e)
