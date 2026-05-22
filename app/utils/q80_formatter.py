import pandas as pd

def format_q80_table(q80_df):
    periods = ["Jan-I", "Jan-II","Feb-I", "Feb-II","Mar-I", "Mar-II","Apr-I", "Apr-II","Mei-I", "Mei-II","Jun-I", "Jun-II","Jul-I", "Jul-II","Ags-I", "Ags-II","Sep-I", "Sep-II","Okt-I", "Okt-II","Nov-I", "Nov-II","Des-I", "Des-II"]
    q80_map = {}
    for _, row in q80_df.iterrows():
        q80_map[row["Periode"]] = row["Q80"]
    values = []
    for p in periods:
        values.append(q80_map.get(p, None))
    formatted_df = pd.DataFrame([values],columns=periods)
    return formatted_df