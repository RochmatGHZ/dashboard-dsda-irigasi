import pandas as pd
import math
import numpy as np

def generate_q80_table(df):
    periods = ["Jan-I", "Jan-II","Feb-I", "Feb-II","Mar-I", "Mar-II","Apr-I", "Apr-II","Mei-I", "Mei-II","Jun-I", "Jun-II","Jul-I", "Jul-II","Ags-I", "Ags-II","Sep-I", "Sep-II","Okt-I", "Okt-II","Nov-I", "Nov-II","Des-I", "Des-II"]
    result_dict = {}
    max_length = 0
    for period in periods:
        values = pd.to_numeric(df[period],errors="coerce")
        values = values.dropna()
        values = values[values > 0]
        values = values.tolist()
        sorted_values = sorted(values,reverse=True)
        n = len(sorted_values)
        if n < 3:
            result_dict[period] = []
            continue
        P = round(0.8 * n, 1)
        k = math.floor(P)
        x1_rank = k
        x2_rank = k + 2
        if x2_rank > n:
            x2_rank = n
        x1 = sorted_values[x1_rank - 1]
        x2 = sorted_values[x2_rank - 1]
        q80 = x1 + (((P - x1_rank)/(x2_rank - x1_rank))*(x2 - x1))
        values_column = []
        for i, val in enumerate(sorted_values):
            rank_num = i + 1
            values_column.append(round(val, 3))
            if rank_num == k:
                values_column.append(round(q80, 3))
        result_dict[period] = values_column
        if len(values_column) > max_length:
            max_length = len(values_column)
    for period in periods:
        current_length = len(result_dict[period])
        padding_needed = (max_length-current_length)
        result_dict[period].extend([np.nan]*padding_needed)
    ranking_column = list(range(1,max_length + 1))
    final_df = pd.DataFrame(result_dict)
    final_df.insert(0,"No Urut",ranking_column)
    return final_df