#Level-2
#Task-3 API Integration
import requests

API_KEY = "495df3767f51083cd92fbc91a5e562e4"

city = input("Enter city: ")

url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)

print(f"Status Code: {response.status_code}") 
print(f"Response: {response.text}") 

if response.status_code == 200:
    data = response.json()
    print(f"Weather in {data['name']}: {data['weather'][0]['description'].capitalize()}")
    print(f"Temperature: {data['main']['temp']}°C")
else:
    print("Failed to fetch data. Check city name or API key.")
