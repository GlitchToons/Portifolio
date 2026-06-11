import streamlit as st
import folium
from streamlit_folium import st_folium
import pandas as pd
import requests


# Inicializa ou carrega o DataFrame
if "weather_df" not in st.session_state:
    st.session_state.weather_df = pd.DataFrame(columns=["Latitude", "Longitude", "Temperatura (°C)", "Vento (km/h)", "Pressão (hPa)", "Precipitação (mm)"])

st.title("🌍 Visualizador de Clima com Folium")

# Mapa base centrado no Brasil
m = folium.Map( zoom_start=4)

# Permite o clique do usuário
m.add_child(folium.LatLngPopup())

# Exibe o mapa
map_data = st_folium(m, width=700, height=500)

# Verifica se o usuário clicou no mapa
if map_data and map_data.get("last_clicked"):
    lat = map_data["last_clicked"]["lat"]
    lon = map_data["last_clicked"]["lng"]

    # 🔗 Chamada à API Open-Meteo
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m,wind_speed_10m,pressure_msl,precipitation"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        try:
            # Obtém os primeiros dados da previsão horária
            temp = data["hourly"]["temperature_2m"][0]
            wind = data["hourly"]["wind_speed_10m"][0]
            pressure = data["hourly"]["pressure_msl"][0]
            precip = data["hourly"]["precipitation"][0]

            # Adiciona ao DataFrame
            new_row = {
                "Latitude": lat,
                "Longitude": lon,
                "Temperatura (°C)": temp,
                "Vento (km/h)": wind,
                "Pressão (hPa)": pressure,
                "Precipitação (mm)": precip
            }
            st.session_state.weather_df = pd.concat([st.session_state.weather_df, pd.DataFrame([new_row])], ignore_index=True)

        except Exception as e:
            st.error("Erro ao processar dados da API.")
    else:
        st.error("Não foi possível obter os dados meteorológicos.")

# Exibe os dados salvos
st.subheader("Dados coletados:")
st.dataframe(st.session_state.weather_df)

