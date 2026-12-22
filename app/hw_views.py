# Natthakit Wichaswat (biw)
# 680510671
# sec001

from flask import jsonify, render_template
import string
import json
from urllib.request import urlopen
from flask import jsonify
from app import app
from datetime import datetime

url = "https://air-quality-api.open-meteo.com/v1/air-quality?latitude=18.8037949&longitude=98.9499454&hourly=pm10,pm2_5,us_aqi&current=us_aqi,pm2_5,pm10&timezone=Asia%2FBangkok"
url2 = "https://historical-forecast-api.open-meteo.com/v1/forecast?latitude=7.0084&longitude=100.4767&start_date=2025-11-01&end_date=2025-12-07&daily=precipitation_sum&hourly=temperature_2m&timezone=Asia%2FBangkok"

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
@app.route("/lab03/hw03_prcp/")
def hw03_prcp():
    # construct API URL with lat/lon and date range
    # fetch data using urlopen
    response_hatyai = read_web_page(url2)
    data_json_hatyai = json.loads(response_hatyai)

    # process daily precipitation data
    day = []
    # compute day of week for each date
    for i in data_json_hatyai["daily"]["time"]:
        date_string = i
        date_object = datetime.strptime(date_string, '%Y-%m-%d')
        day_of_week = i[8:] + " " + date_object.strftime('%a')[:2] 
        day.append(day_of_week)
    
    prec_sum = []
    previous = -1
    for i in data_json_hatyai["daily"]["precipitation_sum"]:
        if previous == -1:
            previous = i
            prec_sum.append(str(i))
        else:
            if i > previous:
                a = "↑" + str(i)
                prec_sum.append(a)
            elif i < previous:
                a = "↓" + str(i)
                prec_sum.append(a)
            else:
                a = "↔" + str(i)
                prec_sum.append(a) 
            previous = i
    # generate trend arrows
    # assign weekend class
    # organize by month (columns)
    x = []
    for d, p in zip(day, prec_sum):
        part = p.split(" ", 1)
        if len(part) == 2:
            arrow, prcp = part
        else:
            arrow, prcp = "", part[0]

        x.append({
            "day": d[:2] + " " + d[3:5].title(),  
            "weekend": d[3:].upper() in ("SAT", "SUN"),
            "arrow": arrow,
            "prcp": prcp,
        })

    nov = x[:30]
    dec = x[30:]

    return render_template('lab03/hw03_prcp.html', nov=nov, dec=dec)

@app.route("/hw04")
def hw04_rwd():
    return  app.send_static_file('hw04_rwd.html')

