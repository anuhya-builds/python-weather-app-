# python-weather-app-
#  Python Weather App

A clean, minimal weather web app built with Python and Flask that shows real-time weather data for any city in the world.

## Live Features
-  Search weather by city name
-  Auto-detect your current location
-  5-day forecast with min/max temperatures
-  Dark / Light mode toggle
-  Feels like temperature
-  Humidity, wind speed, visibility & pressure

##  Tech Stack
- Backend: Python 3, Flask
- API: OpenWeatherMap (free tier)
- Frontend: HTML, CSS (vanilla)

##  Screenshot
> Search any city and get instant live weather data

##  How to Run Locally

1. Clone the repo
   \```bash
   git clone https://github.com/anuhya-builds/python-weather-app-.git
   cd python-weather-app-
   \```

2. Create a virtual environment
   \```bash
   python -m venv venv
   venv\Scripts\activate
   \```

3. Install dependencies
   \```bash
   pip install flask requests python-dotenv
   \```

4. Create a `.env` file and add your API key
   \```
   WEATHER_API_KEY=your_openweathermap_key_here
   \```
   Get a free key at [openweathermap.org](https://openweathermap.org/api)

5. Run the app
   \```bash
   python app.py
   \```

6. Open your browser at **http://localhost:5000**

##  Project Structure
\```
weather-app/
├── app.py          # Flask backend & API calls
├── templates/
│   └── index.html  # Frontend UI
├── .env            # API key (not uploaded)
└── .gitignore
\```
