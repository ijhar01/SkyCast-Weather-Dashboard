from pydantic import BaseModel
from datetime import datetime


class WeatherResponse(BaseModel):
  id:int
  city:str
  temperature:float
  feels_like:float
  humidity:int
  pressure:int
  wind_speed:float
  description:str
  icon:str
  created_at:datetime
