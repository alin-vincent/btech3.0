import tabula
# Read the PDF and convert all tables into a list of DataFrames
df_list = tabula.read_pdf("p4_engg_stray.pdf", pages='all')
# Combine and save to CSV
import pandas as pd
df_final = pd.concat(df_list)
df_final.to_csv("allotment_data.csv", index=False)