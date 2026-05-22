import os
import pandas as pd

from app.utils.excel_reader import (get_excel_files,get_sheet_names,load_sheet_data)

def build_master_dataframe():
    master_data = []
    excel_files = get_excel_files()
    for excel_file in excel_files:
        uptd_name = os.path.splitext(excel_file)[0]
        sheet_names = get_sheet_names(excel_file)
        for sheet_name in sheet_names:
            df = load_sheet_data(excel_file,sheet_name)
            df.insert(0,"UPTD",uptd_name)
            df.insert(1,"Irigasi",sheet_name)
            master_data.append(df)
    master_df = pd.concat(master_data,ignore_index=True)
    return master_df