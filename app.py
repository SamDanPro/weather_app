from flask import Flask, request
import requests
import os

app = Flask(__name__)
API_KEY = os.getenv('WEATHER_API_KEY', 'demo_yandex_weather_api_key_ca6d09349ba0')

# Координаты городов
CITIES = {
    'Moscow': ('55.7558', '37.6176'),
    'London': ('51.5074', '-0.1278'),
    'Tokyo': ('35.6895', '139.6917'),

}

@app.route('/')

def weather():
    city = request.args.get('city', 'Moscow').title()

    lat, lon = CITIES[city]

    try:
        url = f"https://api.weather.yandex.ru/v2/forecast?lat={lat}&lon={lon}&extra=false"
        headers = {'X-Yandex-API-Key': API_KEY}
        resp = requests.get(url, headers=headers, timeout=10)
        data = resp.json()

        temp = data['fact']['temp']
        return f"""
        <h1>t {city}: {temp}°C</h1>
        <p><a href="/">t in Moscow</a> | 
           <a href="/?city=London">t in London</a> | 
           <a href="/?city=Tokyo">t in Tokyo</a></p>
        """
    except Exception as e:
        return f"<h1> Ошибка API: {str(e)[:100]}</h1>", 502

@app.route('/health')
def health():
    return "OK", 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
