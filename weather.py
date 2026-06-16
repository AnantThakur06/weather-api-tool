import requests

try :
    city = input("Enter city name: ").strip()

    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    geo_response = requests.get(geo_url)
    geo_data = geo_response.json()

    latitude = geo_data['results'][0]['latitude']
    longitude = geo_data['results'][0]['longitude']

    
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m"
    weather_response = requests.get(weather_url)
    weather_data = weather_response.json()

    temperature = weather_data['current']['temperature_2m']
    humidity = weather_data['current']['relative_humidity_2m']
    print(f"{city}: {temperature}°C, Humidity: {humidity}%")

except KeyError:
    print("Please enter correct city name !")

