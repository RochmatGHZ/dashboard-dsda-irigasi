import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from app.utils.excel_reader import (get_excel_files,get_sheet_names,load_sheet_data)
from app.engines.q80_engine import (calculate_q80)
from app.utils.q80_formatter import (format_q80_table)
from app.engines.q80_table_engine import (generate_q80_table)
from app.engines.statistics_engine import (generate_statistics)
from app.engines.fdc_engine import (generate_fdc)
from app.engines.seasonal_engine import (generate_seasonal_data)
from app.engines.heatmap_engine import (generate_heatmap_data)


st.title("Debit Air per Irigasi")
st.markdown("Analisis debit air irigasi berdasarkan UPTD dan Irigasi.")

excel_files = get_excel_files()
metadata_df = pd.read_excel("assets/metadata_irigasi.xlsx")
metadata_df.columns = (metadata_df.columns.str.strip())
uptd_tabs = st.tabs([file.replace(".xlsx", "")for file in excel_files])

for tab, excel_file in zip(uptd_tabs,excel_files):
    with tab:
        uptd_name = excel_file.replace(".xlsx", "")

        st.header(f"UPTD: {uptd_name}")
        sheet_names = get_sheet_names(excel_file)
        selected_sheet = st.pills("Pilih Irigasi",sheet_names,default=sheet_names[0],key=f"pills_{uptd_name}")
        df = load_sheet_data(excel_file,selected_sheet)
        
        st.subheader(f"Irigasi: {selected_sheet}")
        metadata_row = metadata_df[metadata_df["Irigasi"].astype(str).str.strip()==str(selected_sheet).strip()]
        if not metadata_row.empty:
            metadata_row = metadata_row.iloc[0]
            col2, col3, col4, col5 = st.columns(4)
            with col2:
                st.metric("Bendungan",metadata_row["Bendung"])
            with col3:
                st.metric("Sungai",metadata_row["Sungai"])
            with col4:
                st.metric("Kabupaten/Kota",metadata_row["Kabupaten"])
            with col5:
                st.metric("Luas",f"{metadata_row['Luas']} Ha")
            st.divider()

        st.header("Operational Data")
        edited_df = st.data_editor(df,use_container_width=True,num_rows="dynamic",hide_index=True,key=f"editor_{uptd_name}_{selected_sheet}")

        st.header("Debit Andalan Q80")
        q80_df = calculate_q80(edited_df)
        formatted_q80 = format_q80_table(q80_df)
        st.dataframe(formatted_q80,use_container_width=True)

        st.header("Q80 Ranking Table")
        q80_table = generate_q80_table(edited_df)
        st.dataframe(q80_table,use_container_width=True)

        st.header("Statistics Analysis")
        stats_df = generate_statistics(edited_df)
        mean_value = stats_df.loc[stats_df["Metric"] == "Mean","Value"].values[0]
        median_value = stats_df.loc[stats_df["Metric"] == "Median","Value"].values[0]
        std_value = stats_df.loc[stats_df["Metric"] == "Std Dev","Value"].values[0]
        var_value = stats_df.loc[stats_df["Metric"] == "Variance","Value"].values[0]
        min_value = stats_df.loc[stats_df["Metric"] == "Min","Value"].values[0]
        max_value = stats_df.loc[stats_df["Metric"] == "Max","Value"].values[0]
        cv_value = stats_df.loc[stats_df["Metric"] == "CV","Value"].values[0]

        col1, col2, col3, col4, col5, col6, col7= st.columns(7)
        with col1:
            st.metric("Mean",round(mean_value, 3))
        with col2:
            st.metric("Median",round(median_value, 3))
        with col3:
            st.metric("Std Dev",round(std_value, 3))
        with col4:
            st.metric("Variance",round(var_value, 3))
        with col5:
            st.metric("Minimum",round(min_value, 3))
        with col6:
            st.metric("Maximum",round(max_value, 3))
        with col7:
            st.metric("CV",round(cv_value, 3))

        st.header("Flow Duration Curve")
        fdc_df = generate_fdc(edited_df)
        fdc_fig = px.line(fdc_df,x="Probability (%)",y="Debit",title="Flow Duration Curve")
        st.plotly_chart(fdc_fig,use_container_width=True)
        seasonal_df = generate_seasonal_data(edited_df)

        st.header("Average Debit vs Debit Andalan Q80")
        periods = seasonal_df["Period"]
        average_debit = seasonal_df["Average Debit"]
        q80_values = formatted_q80.iloc[0]
        fig_combo = go.Figure()
        fig_combo.add_trace(go.Bar(x=periods,y=average_debit,name="Average Debit"))
        fig_combo.add_trace(go.Scatter(x=periods,y=q80_values.values,mode="lines+markers",name="Debit Andalan Q80"))
        fig_combo.update_layout(title="Average Debit vs Debit Andalan Q80",xaxis_title="Period",yaxis_title="Debit",hovermode="x unified",template="plotly_dark")
        st.plotly_chart(fig_combo,use_container_width=True)

        st.header("Distribusi Debit Air (Boxplot)")
        boxplot_fig = go.Figure()
        for period in periods:
            values = pd.to_numeric(edited_df[period],errors="coerce").dropna()
            boxplot_fig.add_trace(go.Box(y=values,name=period,boxmean=True))
        boxplot_fig.update_layout(template="plotly_dark",height=600,xaxis_title="Periode",yaxis_title="Debit (m3/detik)")
        st.plotly_chart(boxplot_fig,use_container_width=True)

        st.header("Heatmap Analysis")
        heatmap_df = generate_heatmap_data(edited_df)
        heatmap_fig = px.imshow(heatmap_df.iloc[:, 1:],labels=dict(x="Period",y="Year",color="Debit"),x=heatmap_df.columns[1:],y=heatmap_df["Tahun"],aspect="auto",title="Hydrology Debit Heatmap")
        st.plotly_chart(heatmap_fig,use_container_width=True)
