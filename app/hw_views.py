# Natthakit Wichaswat (biw)
# 680510671
# sec001


import json
from urllib.request import urlopen
from flask import jsonify
from app import app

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
    for i in data_json_hatyai["daily"]["time"].item():
        date_string = data_json_hatyai["daily"]["time"][i]
        date_object = datetime.strptime(date_string, '%Y-%m-%d')
        day_of_week = data_json_hatyai["daily"]["time"][i][8:] + " " + date_object.strftime('%a')[:2] 
        day.append(day_of_week)
    
    prec_sum = []
    previous = -1
    for i in data_json_hatyai["precipitation_sum"].item():
        if previous == -1:
            previous = i
            prec_sum.append(string(i))
        else:
            if i > previous:
                a = "↑" + string(i)
                prec_sum.append(a)
            elif i < previous:
                a = "↓" + string(i)
                prec_sum.append(a)
            else:
                a = "↔" + string(i)
                prec_sum.append(a) 
            previous = i
    # generate trend arrows
    # assign weekend class
    # organize by month (columns)
    month = ["NOV 2025", "DEC 2025"]
    
    return render_template('lab03/hw03_prcp.html', day=day, prec_sum=prec_sum, month=month)
