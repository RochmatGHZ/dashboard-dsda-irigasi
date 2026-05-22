import pandas as pd
import numpy as np

def get_numeric_values(df):
    periods = ["Jan-I", "Jan-II","Feb-I", "Feb-II","Mar-I", "Mar-II","Apr-I", "Apr-II","Mei-I", "Mei-II","Jun-I", "Jun-II","Jul-I", "Jul-II","Ags-I", "Ags-II","Sep-I", "Sep-II","Okt-I", "Okt-II","Nov-I", "Nov-II","Des-I", "Des-II"]
    all_values = []
    for period in periods:
        values = pd.to_numeric(df[period],errors="coerce")
        values = values.dropna()
        values = values[values > 0]
        all_values.extend(values.tolist())
    return np.array(all_values)

def generate_statistics(df):
    values = get_numeric_values(df)
    stats = {"Mean": round(np.mean(values),3),
        "Median": round(np.median(values),3),
        "Std Dev": round(np.std(values),3),
        "Variance": round(np.var(values),3),
        "Min": round(np.min(values),3),
        "Max": round(np.max(values),3),
        "CV": round(np.std(values)/np.mean(values),3)}
    stats_df = pd.DataFrame(list(stats.items()),columns=["Metric","Value"])
    return stats_df