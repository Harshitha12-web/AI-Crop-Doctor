import streamlit as st
import google.generativeai as genai
from PIL import Image
import requests

# =========================
# CONFIGURATION
# =========================

import os

GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
WEATHER_API_KEY = st.secrets["WEATHER_API_KEY"]

genai.configure(api_key=GEMINI_API_KEY)

# =========================
# PAGE SETTINGS
# =========================

st.set_page_config(
    page_title="AI Crop Doctor",
    page_icon="🌱",
    layout="centered"
)

# =========================
# HEADER
# =========================

st.title("🌱 AI Crop Doctor")

st.info(
    "Upload a crop image and receive AI-powered disease detection, treatment suggestions, and weather-based farming guidance."
)

st.warning(
    "⚠️ This tool provides AI-based guidance only. For severe crop issues, consult an agricultural expert."
)

# =========================
# LANGUAGE SELECTION
# =========================

language = st.selectbox(
    "🌐 Choose Language",
    [
        "English",
        "Hindi",
        "Telugu",
        "Tamil",
        "Kannada",
        "Malayalam",
        "Marathi",
        "Bengali",
        "Gujarati",
        "Punjabi",
        "Odia",
        "Assamese",
        "Urdu",
        "Sanskrit",
        "Konkani",
        "Manipuri",
        "Nepali",
        "Bodo",
        "Dogri",
        "Maithili",
        "Santali",
        "Kashmiri",
        "Sindhi",
        "French",
        "Spanish",
        "German",
        "Chinese",
        "Japanese",
        "Korean",
        "Arabic"
    ]
)

# =========================
# IMAGE UPLOAD
# =========================

st.header("📸 Crop Disease Detection")

uploaded_file = st.file_uploader(
    "Upload Plant Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Plant Image",
        use_container_width=True
    )

    if st.button("🔍 Analyze Crop"):

        try:

            with st.spinner("Analyzing crop image..."):

                model = genai.GenerativeModel(
                    "gemini-2.5-flash"
                )

                prompt = f"""
                You are an expert agricultural advisor.

                Analyze the uploaded crop image.

                Reply only in {language}.

                Provide:

                🌱 Disease Name

                📊 Confidence Level (%)

                🔍 Symptoms

                ⚠️ Possible Causes

                💊 Treatment Recommendations

                🛡️ Prevention Tips

                📌 Limitations of AI Prediction

                👨‍🌾 When to Consult an Agricultural Expert

                Keep explanations simple and easy for farmers.
                """

                response = model.generate_content(
                    [image, prompt]
                )

                st.success("Analysis Complete")

                st.subheader("📋 Diagnosis Report")

                st.write(response.text)

        except Exception as e:

            st.error(f"Analysis failed: {e}")

# =========================
# WEATHER SECTION
# =========================

st.divider()

st.header("🌦 Weather Advisory")

city = st.text_input(
    "Enter Your City"
)

if st.button("📍 Get Weather Advice"):

    if city:

        try:

            url = (
                f"https://api.openweathermap.org/data/2.5/weather"
                f"?q={city}"
                f"&appid={WEATHER_API_KEY}"
                f"&units=metric"
            )

            data = requests.get(url).json()

            if str(data.get("cod")) == "200":

                temp = data["main"]["temp"]
                humidity = data["main"]["humidity"]
                weather = data["weather"][0]["description"]

                st.success("Weather Data Retrieved")

                st.write(f"🌡 Temperature: {temp} °C")
                st.write(f"💧 Humidity: {humidity}%")
                st.write(f"☁️ Condition: {weather}")

                # Rule-Based Recommendations
                st.subheader("🌱 Farming Recommendations")

                if temp > 35:
                    st.warning(
                        "High temperature detected. Increase irrigation and avoid midday watering."
                    )

                elif temp < 15:
                    st.warning(
                        "Low temperature detected. Protect sensitive crops from cold stress."
                    )

                else:
                    st.success(
                        "Temperature conditions are generally suitable for crop growth."
                    )

                if humidity > 80:
                    st.warning(
                        "High humidity may increase the risk of fungal diseases."
                    )

                elif humidity < 30:
                    st.warning(
                        "Low humidity may cause moisture stress in crops."
                    )

                else:
                    st.success(
                        "Humidity levels are within a healthy range."
                    )

            else:
                st.error(
                    f"Error: {data.get('message', 'City not found')}"
                )

        except Exception as e:

            st.error(f"Weather service error: {e}")

# =========================
# FOOTER
# =========================

st.divider()

st.caption(
    "Built using Streamlit • Gemini AI • OpenWeather API"
)