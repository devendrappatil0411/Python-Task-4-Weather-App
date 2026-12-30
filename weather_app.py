
import requests

print("==============================")
print("       WEATHER APP")
print("==============================")

city = input("Enter city name: ")

try:
    # Get city coordinates
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_response = requests.get(
        geo_url,
        params={"name": city, "count": 1},
        timeout=15
    )

    geo_response.raise_for_status()
    geo_data = geo_response.json()

    if not geo_data.get("results"):
        print("City not found!")

    else:
        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        # Get weather information
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,"
                           "apparent_temperature,wind_speed_10m,"
                           "weather_code"
            },
            timeout=15
        )

        weather_response.raise_for_status()
        weather = weather_response.json()["current"]

        print("\n======= WEATHER REPORT =======")
        print("City:", location["name"])
        print("Country:", location.get("country", "Unknown"))
        print("Temperature:", weather["temperature_2m"], "°C")
        print("Feels Like:", weather["apparent_temperature"], "°C")
        print("Humidity:", weather["relative_humidity_2m"], "%")
        print("Wind Speed:", weather["wind_speed_10m"], "km/h")
        print("Weather Code:", weather["weather_code"])
        print("==============================")

except requests.exceptions.RequestException:
    print("Internet connection or weather service error!")

except (KeyError, IndexError):
    print("Unable to read weather information.")

print("\nThank you for using Weather App!")
