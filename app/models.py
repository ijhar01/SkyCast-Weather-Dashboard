from sqlalchemy import Column,String,Integer,Float,DateTime
from datetime import datetime
from app.database import Base

class Weather(Base):
  __tablename__ = "weather"
  
  id=Column(Integer,primary_key=True,index=True)
  city=Column(String)
  temperature=Column(Float)
  feels_like=Column(Float)
  humidity= Column(Integer)
  pressure=Column(Integer)
  wind_speed=Column(Float)
  description=Column(String)
  icon=Column(String)
  created_at=Column(DateTime,default=datetime.utcnow)