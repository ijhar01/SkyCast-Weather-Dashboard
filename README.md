
# 🌤 SkyCast – Weather Dashboard

A modern Weather Dashboard built using Python, FastAPI, SQLite, SQLAlchemy, HTML, CSS, and JavaScript.

## 🚀 Features

- Search weather by city name.
- Real-time weather information.
- Temperature and feels-like temperature.
- Humidity and wind speed.
- Atmospheric pressure.
- Weather icons and descriptions.
- Recent search history.
- SQLite database integration.
- Responsive and modern user interface.

## 🛠️ Technologies Used

- Python
- FastAPI
- SQLite3
- SQLAlchemy
- HTML5
- CSS3
- JavaScript
- OpenWeatherMap API

## 📂 Project Structure

weather_app/
- app/
  - main.py
  - database.py
  - models.py
  - schemas.py
  - crud.py
  - weather_service.py
- static/
  - index.html
- .env
- .gitignore
- requirements.txt

## ⚙️ Installation

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project:

   cd weather_app

3. Create a virtual environment:

   python -m venv venv

4. Activate virtual environment:

   Windows:
   venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

6. Create a `.env` file:

   WEATHER_API_KEY=your_openweathermap_api_key

7. Run the application:

   uvicorn app.main:app --reload

8. Open in browser:

   http://127.0.0.1:8000

## 🔑 API Provider

OpenWeatherMap:
https://openweathermap.org/api

## 👨‍💻 Author

Developed as a Python FastAPI Weather Application project.
