import requests

API_KEY = "66a07a9a7861d7806ebb74bec34b409b"   # Replace with your actual API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

while True:
    city = input("Enter city name : ")

    if city.strip() == "QUIT":
        print("Exiting the program.")
        break

    # Construct API URL
    request_url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(request_url)


    if response.status_code == 200:
        data = response.json()
         
        
        # Extracting useful information
        weather = data['weather'][0]['description']
        temperature = data['main']['temp']
        feels = data['main']['feels_like']
        humidity = data['main']['humidity']
        wind = data['wind']['speed']
        
        print(f"\n📍 City: {city.capitalize()}")
        print(f"🌤 Weather: {weather.capitalize()}")
        print(f"🌡 Temperature: {temperature}°C")
        print(f"🤗 Feels Like: {feels}°C")
        print(f"💧 Humidity: {humidity}%")
        print(f"💨 Wind Speed: {wind} m/s")
    else:
        print("❌ Error: Unable to fetch weather data. Please check the city name.")
