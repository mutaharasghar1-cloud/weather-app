import requests
import streamlit as st


def get_weather(city):
    url = "https://wttr.in/" + city + "?format=j1"
    response = requests.get(url)
    return response.json()


def show_current(data, city):
    now = data["current_condition"][0]
    st.header("Current Weather in " + city)
    st.write("Temperature :", now["temp_C"], "C")
    st.write("Feels like  :", now["FeelsLikeC"], "C")
    st.write("Condition   :", now["weatherDesc"][0]["value"])
    st.write("Humidity    :", now["humidity"], "%")
    st.write("Wind speed  :", now["windspeedKmph"], "km/h")


def show_forecast(data):
    st.header("3-Day Forecast")
    for day in data["weather"]:
        date = day["date"]
        low = day["mintempC"]
        high = day["maxtempC"]
        condition = day["hourly"][4]["weatherDesc"][0]["value"]  # around noon
        st.write(date, "| Min:", low, "C | Max:", high, "C |", condition)


def give_advice(data):
    temp = int(data["current_condition"][0]["temp_C"])
    st.header("Advice")
    if temp < 10:
        st.write("It is cold. Wear a jacket.")
    elif temp < 25:
        st.write("The weather is pleasant.")
    else:
        st.write("It is hot. Drink water.")


st.title("Weather Forecast App")

city = st.text_input("Enter city name")

if st.button("Search"):
    if city == "":
        st.write("Please type a city name.")
    else:
        try:
            data = get_weather(city)
            show_current(data, city)
            show_forecast(data)
            give_advice(data)
        except:
            st.write("Could not get weather. Check the city name or your internet.")
