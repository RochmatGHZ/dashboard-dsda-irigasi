import os
import pandas as pd

DATA_FOLDER = "clean_data"

def get_excel_files():
    return [f for f in os.listdir(DATA_FOLDER)if f.endswith(".xlsx")]
def get_sheet_names(excel_file):
    file_path = os.path.join(DATA_FOLDER,excel_file)
    excel = pd.ExcelFile(file_path)
    return excel.sheet_names
def load_sheet_data(excel_file,sheet_name):
    file_path = os.path.join(DATA_FOLDER,excel_file)
    df = pd.read_excel(file_path,sheet_name=sheet_name)
    period_columns = ["Tahun","Jan-I", "Jan-II","Feb-I", "Feb-II","Mar-I", "Mar-II","Apr-I", "Apr-II","Mei-I", "Mei-II","Jun-I", "Jun-II","Jul-I", "Jul-II","Ags-I", "Ags-II","Sep-I", "Sep-II","Okt-I", "Okt-II","Nov-I", "Nov-II","Des-I", "Des-II"]
    df.columns = period_columns
    invalid_values = ["-",""," "]
    df = df.replace(invalid_values,pd.NA)
    for col in period_columns[1:]:
        df[col] = pd.to_numeric(df[col],errors="coerce")
    return df