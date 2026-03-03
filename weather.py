import pyttsx3
import requests
import json
city = input("Enter the name of the city: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=1ee608d7aebbaccd185c63084e9f37df&units=metric"


r = requests.get(url)
dic = json.loads(r.text)
w=dic["main"]["temp"]
y=dic["main"]["humidity"]
print("City:", dic["name"])
print("Temperature:", w, "°C")
print("Weather:", dic["weather"][0]["description"])
print("Humidity:", y, "%")
pyttsx3.speak(f"The current temperature of  {city} is {w} degrees")
pyttsx3.speak(f"current humidity is {y} %")