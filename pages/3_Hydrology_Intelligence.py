import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from sklearn.preprocessing import StandardScaler
from plotly.subplots import make_subplots
from app.utils.master_builder import (build_master_dataframe)

st.title("Data Master")
master_df = build_master_dataframe()

st.divider()

st.subheader("Filter UPTD")
uptd_options = sorted(master_df["UPTD"].unique())
selected_uptd = st.segmented_control("Pilih UPTD",options=["All"] + uptd_options,selection_mode="multi",default=["All"])
if ("All" in selected_uptd or len(selected_uptd) == 0):
    filtered_uptd_df = master_df.copy()
else:
    filtered_uptd_df = master_df[master_df["UPTD"].isin(selected_uptd)]
available_irigasi = sorted(filtered_uptd_df["Irigasi"].unique())
selected_irigasi = st.segmented_control("Pilih Irigasi", options=["All"] + available_irigasi, selection_mode="multi",default=["All"])
if ("All" in selected_irigasi or len(selected_irigasi) == 0):
    filtered_df = filtered_uptd_df.copy()
else:
    filtered_df = filtered_uptd_df[filtered_uptd_df["Irigasi"].isin(selected_irigasi)]

st.divider()
st.subheader("Master Dataset")
st.dataframe(filtered_df, use_container_width=True, hide_index=True)
periods = ["Jan-I", "Jan-II","Feb-I", "Feb-II","Mar-I", "Mar-II","Apr-I", "Apr-II","Mei-I", "Mei-II","Jun-I", "Jun-II","Jul-I", "Jul-II","Ags-I", "Ags-II","Sep-I", "Sep-II","Okt-I", "Okt-II","Nov-I", "Nov-II","Des-I", "Des-II"]

for col in periods:
    filtered_df[col] = pd.to_numeric(filtered_df[col],errors="coerce")

st.header("Seasonal Pattern per UPTD")
seasonal_df = filtered_df.groupby("UPTD")[periods].mean()
line_fig = go.Figure()
for uptd in seasonal_df.index:
    line_fig.add_trace(go.Scatter(x=periods,y=seasonal_df.loc[uptd],mode="lines+markers",name=uptd))
line_fig.update_layout(template="plotly_dark",height=600,title="Pola Musiman Debit Regional",xaxis_title="Periode",yaxis_title="Debit")
st.plotly_chart(line_fig,use_container_width=True)

st.header("Distribusi Debit Regional")
boxplot_fig = go.Figure()
for uptd in filtered_df["UPTD"].unique():
    uptd_values = filtered_df[filtered_df["UPTD"] == uptd][periods].values.flatten()
    uptd_values = pd.to_numeric(uptd_values,errors="coerce")
    uptd_values = pd.Series(uptd_values).dropna()
    boxplot_fig.add_trace(go.Box(y=uptd_values,name=uptd,boxmean=True))
boxplot_fig.update_layout(template="plotly_dark",height=700,title="Distribusi Debit per UPTD",yaxis_title="Debit")
st.plotly_chart(boxplot_fig,use_container_width=True)

st.header("Treemap Debit Regional")
treemap_df = filtered_df.copy()
treemap_df["Average Debit"] = treemap_df[periods].mean(axis=1)
treemap_grouped = treemap_df.groupby(["UPTD", "Irigasi"])["Average Debit"].mean().reset_index()
treemap_fig = px.treemap(treemap_grouped, path=["UPTD", "Irigasi"],values="Average Debit",color="Average Debit",title="Hierarki Debit Regional")
treemap_fig.update_layout(template="plotly_dark",height=700)
st.plotly_chart(treemap_fig,use_container_width=True)

st.header("Hydrology Scatter Analysis")
scatter_rows = []
for irigasi in filtered_df["Irigasi"].unique():
    temp_df = filtered_df[filtered_df["Irigasi"] == irigasi]
    values = temp_df[periods].values.flatten()
    values = pd.to_numeric(values,errors="coerce")
    values = pd.Series(values).dropna()
    if len(values) == 0:
        continue
    scatter_rows.append({"UPTD":temp_df["UPTD"].iloc[0],"Irigasi":irigasi,"Mean":values.mean(),"Std":values.std(),"Max":values.max()})
scatter_df = pd.DataFrame(scatter_rows)
scatter_fig = px.scatter(scatter_df,x="Mean",y="Std",size="Max",color="UPTD",hover_name="Irigasi",title="Hydrology Stability Analysis")
scatter_fig.update_layout(template="plotly_dark",height=800)
st.plotly_chart(scatter_fig,use_container_width=True)

analytics_df = filtered_df.copy()
analytics_df[periods] = analytics_df[periods].apply(pd.to_numeric,errors="coerce")
analytics_df = analytics_df.dropna(subset=periods,how="all")
analytics_values = analytics_df[periods].fillna(0)
scaler = StandardScaler()
scaled_data = scaler.fit_transform(analytics_values)

st.header("Correlation Matrix")
corr_matrix = analytics_values.corr()
corr_fig = px.imshow(corr_matrix, text_auto=True,aspect="auto",title="Correlation Matrix Antar Periode")
corr_fig.update_layout(template="plotly_dark",height=900)
st.plotly_chart(corr_fig,use_container_width=True)

st.header("Sunburst Hierarchical Analysis")
sunburst_df = filtered_df.copy()
sunburst_df["Average Debit"] = sunburst_df[periods].mean(axis=1)
sunburst_grouped = sunburst_df.groupby(["UPTD", "Irigasi"])["Average Debit"].mean().reset_index()
sunburst_fig = px.sunburst(sunburst_grouped,path=["UPTD","Irigasi"],values="Average Debit",color="Average Debit",title="Hierarchical Debit Distribution")
sunburst_fig.update_layout(template="plotly_dark",height=800)
st.plotly_chart(sunburst_fig,use_container_width=True)

st.header("Facet Seasonal Analysis per Irigasi")
facet_df = filtered_df.copy()
facet_long = facet_df.melt(id_vars=["UPTD","Irigasi","Tahun"],value_vars=periods,var_name="Periode",value_name="Debit")
facet_long["Debit"] = pd.to_numeric(facet_long["Debit"],errors="coerce")
facet_long = facet_long.dropna(subset=["Debit"])
facet_grouped = facet_long.groupby(["UPTD", "Irigasi", "Periode"])["Debit"].mean().reset_index()
facet_fig = px.line(facet_grouped,x="Periode",y="Debit",color="Irigasi",facet_col="UPTD",facet_col_wrap=2,markers=True,title="Seasonal Pattern per Irigasi")
facet_fig.update_layout(template="plotly_dark",height=1200)
st.plotly_chart(facet_fig,use_container_width=True)

st.header("Facet Flow Duration Curve per UPTD")
unique_uptd = filtered_df["UPTD"].unique()
fdc_facet_fig = make_subplots(rows=(len(unique_uptd) + 1) // 2,cols=2,subplot_titles=[f"UPTD={u}"for u in unique_uptd])

for idx, uptd in enumerate(unique_uptd):
    row = (idx // 2) + 1
    col = (idx % 2) + 1
    uptd_df = filtered_df[filtered_df["UPTD"] == uptd]
    for irigasi in uptd_df["Irigasi"].unique():
        irigasi_df = uptd_df[uptd_df["Irigasi"] == irigasi]
        values = irigasi_df[periods].values.flatten()
        values = pd.to_numeric(values,errors="coerce")
        values = pd.Series(values).dropna()
        sorted_values = sorted(values,reverse=True)
        n = len(sorted_values)
        if n == 0:
            continue
        probability = [
            ((i + 1) / (n + 1)) * 100
            for i in range(n)]
        fdc_facet_fig.add_trace(go.Scatter(x=probability,y=sorted_values,mode="lines",name=irigasi,showlegend=True, text=[irigasi] * len(probability),hovertemplate="<b>%{text}</b><br>" +"Probability: %{x:.2f}%<br>" +"Debit: %{y:.2f}<extra></extra>"),row=row,col=col)
fdc_facet_fig.update_layout(template="plotly_dark",height=1400,title="Flow Duration Curve per Irigasi by UPTD")
st.plotly_chart(fdc_facet_fig,use_container_width=True)