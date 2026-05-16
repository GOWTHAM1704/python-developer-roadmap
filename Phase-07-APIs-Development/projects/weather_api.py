from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

# Note: You usually need an API key from OpenWeatherMap etc.
# This is a mock version for practice.
MOCK_WEATHER_DATA = {
    "london": {"temp": 15, "condition": "Cloudy"},
    "new york": {"temp": 22, "condition": "Sunny"},
    "tokyo": {"temp": 18, "condition": "Rainy"}
}

@app.get("/weather/{city}")
def get_weather(city: str):
    city_lower = city.lower()
    if city_lower in MOCK_WEATHER_DATA:
        return {"city": city.capitalize(), "data": MOCK_WEATHER_DATA[city_lower]}
    else:
        raise HTTPException(status_code=404, detail="City not found in mock data")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
