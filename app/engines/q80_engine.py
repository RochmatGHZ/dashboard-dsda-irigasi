import pandas as pd
import math

def calculate_q80(df):
    periods = ["Jan-I", "Jan-II","Feb-I", "Feb-II","Mar-I", "Mar-II","Apr-I", "Apr-II","Mei-I", "Mei-II","Jun-I", "Jun-II","Jul-I", "Jul-II","Ags-I", "Ags-II","Sep-I", "Sep-II","Okt-I", "Okt-II","Nov-I", "Nov-II","Des-I", "Des-II"]
    q80_results = []
    for period in periods:
        values = pd.to_numeric(df[period],errors="coerce")
        values = values.dropna()
        values = values.tolist()
        if len(values) == 0:
            q80_results.append({"Periode": period,"Jumlah_Data": 0,"Posisi_P": None,"k": None,"k+1": None,"xk": None,"xk+1": None,"Q80": None})
            continue
        sorted_values = sorted(values,reverse=True)
        n = len(sorted_values)
        P = 0.8 * n
        k = math.floor(P)
        d = P - k
        if k <= 0:
            q80 = sorted_values[0]
            xk = sorted_values[0]
            xk1 = sorted_values[0]
            k1 = 1
        elif k >= n:
            q80 = sorted_values[-1]
            xk = sorted_values[-1]
            xk1 = sorted_values[-1]
            k1 = n
        else:
            xk = sorted_values[k - 1]
            xk1 = sorted_values[k]
            k1 = k + 1
            q80 = xk + (((P - k) / (k1 - k))* (xk1 - xk))
        q80_results.append({"Periode": period,"Jumlah_Data": n,"Posisi_P": round(P, 2),"k": k,"k+1": k1,"xk": round(xk, 3),"xk+1": round(xk1, 3),"Q80": round(q80, 3)})
    return pd.DataFrame(q80_results)