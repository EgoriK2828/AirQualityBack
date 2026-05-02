import requests
import random
import time

URL = "http://127.0.0.1:8000/measurements/"

while True:
    data = {
        "device_id": 1,
        "pm25": random.uniform(5, 50),
        "pm10": random.uniform(10, 80),
        "co2": random.randint(300, 800),
        "no2": random.randint(5, 50),
        "temperature": random.uniform(15, 30),
        "humidity": random.randint(30, 80)
    }

    try:
        response = requests.post(URL, json=data)
        print("STATUS:", response.status_code)
        print("RESPONSE:", response.text)
    except Exception as e:
        print("ERROR:", e)

    time.sleep(20)