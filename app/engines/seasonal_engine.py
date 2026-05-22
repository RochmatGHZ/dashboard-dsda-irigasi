import pandas as pd
import numpy as np

def generate_seasonal_data(df):
    periods = ["Jan-I", "Jan-II","Feb-I", "Feb-II","Mar-I", "Mar-II","Apr-I", "Apr-II","Mei-I", "Mei-II","Jun-I", "Jun-II","Jul-I", "Jul-II","Ags-I", "Ags-II","Sep-I", "Sep-II","Okt-I", "Okt-II","Nov-I", "Nov-II","Des-I", "Des-II"]
    averages = []
    for period in periods:
        values = pd.to_numeric(df[period],errors="coerce")
        values = values.dropna()
        values = values[values > 0]
        avg = np.mean(values)
        averages.append(round(avg, 3))
    seasonal_df = pd.DataFrame({"Period": periods,"Average Debit": averages})
    return seasonal_df