import requests

API_KEY = "5c0d64b4e47fc67957a4a598e0761ba5"

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    res = requests.get(url).json()

    if res.get("cod") != 200:
        return {"error": "Invalid city name or API key problem"}

    return {
        "city": city,
        "temp": res["main"]["temp"],
        "condition": res["weather"][0]["description"]
    }
