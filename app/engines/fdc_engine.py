import pandas as pd
import numpy as np

def generate_fdc(df):
    periods = ["Jan-I", "Jan-II","Feb-I", "Feb-II","Mar-I", "Mar-II","Apr-I", "Apr-II","Mei-I", "Mei-II","Jun-I", "Jun-II","Jul-I", "Jul-II","Ags-I", "Ags-II","Sep-I", "Sep-II","Okt-I", "Okt-II","Nov-I", "Nov-II","Des-I", "Des-II"]
    all_values = []
    for period in periods:
        values = pd.to_numeric(df[period],errors="coerce")
        values = values.dropna()
        values = values[values > 0]
        all_values.extend(values.tolist())
    sorted_values = sorted(all_values,reverse=True)
    n = len(sorted_values)
    probabilities = []
    for rank in range(1, n + 1):
        probability = (rank / (n + 1)) * 100
        probabilities.append(round(probability, 2))
    fdc_df = pd.DataFrame({"Probability (%)":probabilities,"Debit":sorted_values})
    return fdc_df