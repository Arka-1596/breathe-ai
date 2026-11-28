import requests
import pandas as pd
import streamlit as st


@st.cache_data(ttl=3600)
def search_city(city):

    response = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={
            "name": city,
            "count": 8,
            "language": "en",
            "format": "json"
        },
        timeout=15
    )

    response.raise_for_status()

    return response.json().get("results", [])


@st.cache_data(ttl=900)
def get_air_quality(latitude, longitude):

    response = requests.get(
        "https://air-quality-api.open-meteo.com/v1/air-quality",
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "us_aqi,pm2_5,pm10",
            "hourly": "us_aqi,pm2_5,pm10",
            "timezone": "auto",
            "forecast_days": 3
        },
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    current = data["current"]

    forecast = pd.DataFrame(data["hourly"])

    forecast["time"] = pd.to_datetime(
        forecast["time"]
    )

    forecast = forecast[
        forecast["time"] >= pd.Timestamp(current["time"])
    ].head(24)

    return current, forecast


def classify_aqi(aqi):

    if aqi is None:
        return "Unavailable", "#777777"

    if aqi <= 50:
        return "Good", "#478C55"

    if aqi <= 100:
        return "Moderate", "#B29C30"

    if aqi <= 150:
        return "Unhealthy for Sensitive Groups", "#D58B36"

    if aqi <= 200:
        return "Unhealthy", "#D9534F"

    if aqi <= 300:
        return "Very Unhealthy", "#9459A9"

    return "Hazardous", "#78283B"


def lowest_aqi_window(forecast):

    valid = forecast.dropna(subset=["us_aqi"])

    if valid.empty:
        return "Unavailable"

    row = valid.loc[valid["us_aqi"].idxmin()]

    return (
        f"{row['time'].strftime('%d %b, %I:%M %p')}"
        f" | Forecast US AQI: {row['us_aqi']:.0f}"
    )