import pandas as pd

def generate_heatmap_data(df):
    periods = ["Jan-I", "Jan-II","Feb-I", "Feb-II","Mar-I", "Mar-II","Apr-I", "Apr-II","Mei-I", "Mei-II","Jun-I", "Jun-II","Jul-I", "Jul-II","Ags-I", "Ags-II","Sep-I", "Sep-II","Okt-I", "Okt-II","Nov-I", "Nov-II","Des-I", "Des-II"]
    heatmap_df = df.copy()
    for period in periods:
        heatmap_df[period] = pd.to_numeric(heatmap_df[period],errors="coerce")
    return heatmap_df