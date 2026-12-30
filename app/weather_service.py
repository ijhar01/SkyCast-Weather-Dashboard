import os
import requests
from dotenv import load_dotenv
from pathlib import Path
from fastapi import HTTPException

load_dotenv(
    Path(__file__).resolve().parent.parent / ".env"
)

API_KEY = os.getenv("WEATHER_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city: str):

    print("API KEY FOUND:", bool(API_KEY))

    if not API_KEY:
        raise HTTPException(
            status_code=500,
            detail="API key missing"
        )

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=15
        )

        print("STATUS:", response.status_code)
        print("RESPONSE:", response.text)

        response.raise_for_status()

        return response.json()

    except requests.RequestException as e:
        print("ERROR:", str(e))

        raise HTTPException(
            status_code=503,
            detail="Weather API connection failed"
        )
