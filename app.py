import requests
import streamlit as st


def get_weather(city):
    url = "https://wttr.in/" + city + "?format=j1"
    response = requests.get(url)
    return response.json()


def get_icon(condition):
    text = condition.lower()
    if "thunder" in text:
        return "⛈️"
    elif "snow" in text:
        return "❄️"
    elif "rain" in text or "drizzle" in text or "shower" in text:
        return "🌧️"
    elif "fog" in text or "mist" in text or "haze" in text:
        return "🌫️"
    elif "cloud" in text or "overcast" in text:
        return "☁️"
    elif "sunny" in text or "clear" in text:
        return "☀️"
    else:
        return "🌤️"


def show_current(data, city):
    now = data["current_condition"][0]
    condition = now["weatherDesc"][0]["value"]

    st.header(get_icon(condition) + " Current Weather in " + city)
    st.subheader(condition)

    # 4 boxes side by side
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("🌡️ Temperature", now["temp_C"] + " °C")
    col2.metric("🤔 Feels like", now["FeelsLikeC"] + " °C")
    col3.metric("💧 Humidity", now["humidity"] + " %")
    col4.metric("💨 Wind", now["windspeedKmph"] + " km/h")


def show_forecast(data):
    st.header("📅 3-Day Forecast")

    dates = []
    lows = []
    highs = []

    # one box for each day
    columns = st.columns(3)
    for i in range(3):
        day = data["weather"][i]
        condition = day["hourly"][4]["weatherDesc"][0]["value"]  # around noon

        dates.append(day["date"])
        lows.append(int(day["mintempC"]))
        highs.append(int(day["maxtempC"]))

        columns[i].subheader(get_icon(condition))
        columns[i].write(day["date"])
        columns[i].write(condition)
        columns[i].write("Min: " + day["mintempC"] + " °C")
        columns[i].write("Max: " + day["maxtempC"] + " °C")

    # line chart of min and max temperature
    st.subheader("📈 Temperature Chart")
    chart_data = {"Date": dates, "Min": lows, "Max": highs}
    st.line_chart(chart_data, x="Date", y=["Min", "Max"])


def give_advice(data):
    temp = int(data["current_condition"][0]["temp_C"])
    st.header("💡 Advice")
    if temp < 10:
        st.info("🧥 It is cold. Wear a jacket.")
    elif temp < 25:
        st.success("😊 The weather is pleasant.")
    else:
        st.warning("🥤 It is hot. Drink water.")


st.set_page_config(page_title="Weather Forecast App", page_icon="🌦️")

st.title("🌦️ Weather Forecast App")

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
            st.error("Could not get weather. Check the city name or your internet.")
