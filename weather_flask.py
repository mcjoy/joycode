from flask import Flask, render_template, request, jsonify
import os
import requests
from dotenv import load_dotenv

load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

app = Flask(__name__)

def get_weather_for_city(city: str):
    if not OPENWEATHER_API_KEY:
        raise RuntimeError("OPENWEATHER_API_KEY not set")
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "units": "metric", "appid": OPENWEATHER_API_KEY}
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    weather = data.get("weather", [{}])[0]
    main = data.get("main", {})
    icon = weather.get("icon")
    icon_url = f"https://openweathermap.org/img/wn/{icon}@2x.png" if icon else None
    return {
        "city": data.get("name"),
        "temp": main.get("temp"),
        "desc": weather.get("description"),
        "icon_url": icon_url,
        "raw": data,
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/weather", methods=["POST"])
def api_weather():
    payload = request.get_json() or {}
    city = payload.get("city", "").strip()
    if not city:
        return jsonify({"error": "city required"}), 400
    try:
        data = get_weather_for_city(city)
        return jsonify(data)
    except requests.HTTPError as e:
        return jsonify({"error": "location not found or API error", "detail": str(e)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
