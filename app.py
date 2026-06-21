from flask import Flask, render_template, request, jsonify
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("WEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

def get_weather_by_city(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)
    return response

def get_weather_by_coords(lat, lon):
    params = {"lat": lat, "lon": lon, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)
    return response

def get_forecast(city=None, lat=None, lon=None):
    if city:
        params = {"q": city, "appid": API_KEY, "units": "metric"}
    else:
        params = {"lat": lat, "lon": lon, "appid": API_KEY, "units": "metric"}
    response = requests.get(FORECAST_URL, params=params)
    return response

def parse_weather(data):
    return {
        "city": data["name"],
        "country": data["sys"]["country"],
        "temp": round(data["main"]["temp"]),
        "feels_like": round(data["main"]["feels_like"]),
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"].capitalize(),
        "icon": data["weather"][0]["icon"],
        "wind": round(data["wind"]["speed"]),
        "pressure": data["main"]["pressure"],
        "visibility": round(data.get("visibility", 0) / 1000, 1),
    }

def parse_forecast(data):
    days = {}
    for item in data["list"]:
        date = item["dt_txt"].split(" ")[0]
        if date not in days:
            days[date] = {
                "date": date,
                "temps": [],
                "icon": item["weather"][0]["icon"],
                "description": item["weather"][0]["description"].capitalize(),
            }
        days[date]["temps"].append(item["main"]["temp"])
    
    forecast = []
    for date, info in list(days.items())[1:6]:
        forecast.append({
            "date": date,
            "min": round(min(info["temps"])),
            "max": round(max(info["temps"])),
            "icon": info["icon"],
            "description": info["description"],
        })
    return forecast

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    forecast = None
    error = None

    if request.method == "POST":
        city = request.form.get("city")
        if city:
            r = get_weather_by_city(city)
            if r.status_code == 200:
                weather = parse_weather(r.json())
                fr = get_forecast(city=city)
                if fr.status_code == 200:
                    forecast = parse_forecast(fr.json())
            else:
                error = "City not found. Please check the spelling."

    return render_template("index.html", weather=weather, forecast=forecast, error=error)

@app.route("/weather-by-location", methods=["POST"])
def weather_by_location():
    data = request.get_json()
    lat = data.get("lat")
    lon = data.get("lon")

    r = get_weather_by_coords(lat, lon)
    if r.status_code == 200:
        weather = parse_weather(r.json())
        fr = get_forecast(lat=lat, lon=lon)
        forecast = parse_forecast(fr.json()) if fr.status_code == 200 else []
        return jsonify({"weather": weather, "forecast": forecast})
    return jsonify({"error": "Location not found"}), 400

if __name__ == "__main__":
    app.run(debug=True)