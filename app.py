import streamlit as st
import requests as req
from dotenv import load_dotenv
import os
st.set_page_config(
    page_title="Weather App",
    page_icon="🌤️",
    layout="wide"
)
load_dotenv()
API_KEY= os.getenv('WEATHER_API_KEY')
st.title("Weather app 🌥️")
st.write("Enter the city name and click the buttion to fetch weather data")
city=st.text_input("Enter City name",key="city_name")
API_URL=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
if(st.button('fetch Weather data') ):
   response=req.get(API_URL)
   if(response.status_code==200):
        data=response.json()
        st.success('weather data Successfully Fetch')

        temperature = data['main']['temp']
        humidity= data['main']['humidity']
        wind_speed= data['wind']['speed']
        weather= data['weather'][0]['main']
        country= data['sys']['country']
        

        st.subheader(f'weather for {city},{country}')
        col1,col2 = st.columns(2)
        col3,col4 = st.columns(2)
        col1.metric('Temperature',f'🌡️{temperature}℃')
        col2.metric('Humidity',f'💦{humidity}%')
        col3.metric('Wind-Speed',f'💨{wind_speed} m/s')
        col4.metric('Weather',f'🌥️{weather}')
else:
        st.error('Invalid city Name')
