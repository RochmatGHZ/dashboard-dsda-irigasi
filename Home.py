import streamlit as st
import pandas as pd
import pydeck as pdk
import json

from app.utils.master_builder import (build_master_dataframe)

st.set_page_config(page_title="Home",layout="wide")
master_df = build_master_dataframe()
periods = ["Jan-I", "Jan-II","Feb-I", "Feb-II","Mar-I", "Mar-II","Apr-I", "Apr-II","Mei-I", "Mei-II","Jun-I", "Jun-II","Jul-I", "Jul-II","Ags-I", "Ags-II","Sep-I", "Sep-II","Okt-I", "Okt-II","Nov-I", "Nov-II","Des-I", "Des-II"]
master_df[periods] = master_df[periods].apply(pd.to_numeric,errors="coerce")
all_values = master_df[periods].values.flatten()
all_values = pd.Series(all_values).dropna()
total_uptd = master_df["UPTD"].nunique()
total_irigasi = master_df["Irigasi"].nunique()
total_data = len(all_values)
max_debit = round(all_values.max(),2)
min_debit = round(all_values.min(),2)
mean_debit = round(all_values.mean(),2)
start_year = int(master_df["Tahun"].min())
end_year = int(master_df["Tahun"].max())

col1, col2, col3 = st.columns([1.2, 3, 1.2])
with col1:
    st.image("assets/Tel-U-Logo.png",width=120)
with col2:
    st.markdown("""<h1 style='text-align:center;'> Dashboard Debit Air DSDA </h1><p style='text-align:center; font-size:20px;'>Sistem Monitoring dan Analisis Debit Air Irigasi Jawa Barat</p>""",unsafe_allow_html=True)
with col3:
    st.image("assets/LogoDSDA.jpg",width=800,use_container_width=True)
st.divider()

st.subheader("Executive Hydrology Overview")
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total UPTD",total_uptd)
k2.metric("Total Irigasi",total_irigasi)
k3.metric("Total Data",f"{total_data:,}")
k4.metric("Rata-rata Debit",mean_debit)
k5, k6, k7, k8 = st.columns(4)
k5.metric("Debit Maksimum",max_debit)
k6.metric("Debit Minimum",min_debit)
k7.metric("Tahun Awal",start_year)
k8.metric("Tahun Akhir",end_year)
st.divider()

st.subheader("West Java Hydrology Coverage Map")
with open("assets/indonesia-province.json","r",encoding="utf-8") as f:
    geojson_data = json.load(f)
west_java_geojson = {"type": "FeatureCollection","features": [geojson_data["features"][14]]}
map_df = pd.DataFrame({"UPTD": ["Ciliwung - Cisadane","Cimanuk - Cisanggarung","Cisadea Cibareno","Citanduy","Citarum","Ciwulan - Cilaki"],"lat": [-6.595,-6.733,-7.192,-7.370,-6.914,-7.650],"lon": [106.816,108.552,106.423,108.353,107.609,108.150]})
polygon_layer = pdk.Layer("GeoJsonLayer",west_java_geojson,opacity=0.8,stroked=True,filled=True,extruded=False,wireframe=True,get_fill_color=[0, 100, 255, 70],get_line_color=[0, 60, 200],line_width_min_pixels=3)
point_layer = pdk.Layer("ScatterplotLayer",data=map_df,get_position='[lon, lat]',get_radius=18000,get_fill_color=[255, 80, 80, 200],pickable=True)
view_state = pdk.ViewState(latitude=-6.903,longitude=107.618,zoom=6.8,pitch=0)
deck = pdk.Deck(map_style="light",layers=[polygon_layer,point_layer],initial_view_state=view_state,tooltip={"text": "{UPTD}"})
st.pydeck_chart(deck)
st.caption("Developed by Telkom University × DSDA Jawa Barat")