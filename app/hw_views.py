# Natthakit Wichaswat (biw)
# 680510671
# sec001


import json
from urllib.request import urlopen
from flask import jsonify
from app import app

url = "https://air-quality-api.open-meteo.com/v1/air-quality?latitude=18.8037949&longitude=98.9499454&hourly=pm10,pm2_5,us_aqi&current=us_aqi,pm2_5,pm10&timezone=Asia%2FBangkok"

def read_web_page(url):
    with urlopen(url) as res:
        return res.read()

@app.route('/weather')
def hw01_localweather():
    return  app.send_static_file('hw01_localweather.html')

@app.route("/api/weather")
def api_weather():
    response = read_web_page(url)

    data_json = json.loads(response)
    d = {
        "AQI_US" : data_json["current"]["us_aqi"],
        "PM10" : data_json["current"]["pm10"],
        "PM2.5": data_json["current"]["pm2_5"],
        "Time": data_json["current"]["time"]
        }
    return jsonify(d)

@app.route("/api/weather2")
def api_weather2():
    response = read_web_page(url)
    data_json = json.loads(response)
    current_time = data_json["current"]["time"]
    index = data_json["hourly"]["time"].index(current_time)
    next_index = index + 1
    next_hr = {
        "AQI_US": data_json["hourly"]["us_aqi"][next_index],
        "PM10": data_json["hourly"]["pm10"][next_index],
        "PM2.5": data_json["hourly"]["pm2_5"][next_index],
        "Time": data_json["hourly"]["time"][next_index],
    }

    return jsonify(next_hr)
