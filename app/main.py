from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session

from app.database import engine,Base,get_db
from app import models,crud
from app.schemas import WeatherResponse
from app.weather_service import get_weather
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path


Base.metadata.create_all(bind=engine)

app = FastAPI()


BASE_DIR = Path(__file__).resolve().parent.parent

@app.get("/",include_in_schema=False)
def serve_home():
  return FileResponse(BASE_DIR/"static"/"index.html")



@app.get("/weather/{city}",response_model=WeatherResponse)
def fetch_weather(city:str,db:Session=Depends(get_db)):
  data= get_weather(city)
  
  
  weather_data = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind_speed": data["wind"]["speed"],
        "description": data["weather"][0]["description"],
        "icon": data["weather"][0]["icon"]
    }

  return crud.create_weather(db,weather_data)


@app.get("/history",response_model=list[WeatherResponse])
def weather_history(db:Session=Depends(get_db)):
  return crud.get_weather_history(db)

@app.get("/history/{city}",response_model=list[WeatherResponse])
def city_history(city:str,db:Session=Depends(get_db)):
  return crud.get_weather_by_city(db,city)


@app.get("/health")
def health_chekc():
  return {
    "status":"healthy"
  }