from sqlalchemy.orm import Session
from app.models import Weather

def create_weather(db:Session, weather_data:dict):
  
  weather = Weather(**weather_data)
  
  db.add(weather)
  db.commit()
  db.refresh(weather)
  
  return weather


def get_weather_history(db:Session):
  
  return(
    db.query(Weather).order_by(Weather.created_at.desc()).all()
  )
  

def get_weather_by_city(db:Session,city:str):
  return (
    db.query(Weather)
    .filter(Weather.city.ilike(city))
    .order_by(Weather.created_at.desc())
    .all()
  )