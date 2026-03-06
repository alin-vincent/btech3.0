import pandas as pd
import camelot
import re

def clean_data(p1_last_rank_final):
    # 'stream' is necessary here to catch text that isn't perfectly inside grid boxes
    tables = camelot.read_pdf(p1_last_rank_final, pages='all', flavor='stream')
    
    final_data = []
    current_branch = ""
    
    for table in tables:
        df = table.df
        for i, row in df.iterrows():
            # Convert row to list of strings
            r = row.astype(str).tolist()
            
            # 1. DETECT NEW BRANCH: Usually a row where column 0 is long and ranks are empty
            # If the row contains "Engineering" but column 3 (SM) is empty, it's a branch header.
            if ("Engineering" in r[0] or "Technology" in r[0] or "B.Tech" in r[0]) and (r[3].strip() == "" or r[3].strip() == "-"):
                current_branch = r[0].replace('\n', ' ').strip()
                continue

            # 2. IDENTIFY COLLEGE ROW: Usually starts with a 3-letter uppercase code (KKE, TVE)
            college_code = r[0].strip()
            if len(college_code) == 3 and college_code.isupper():
                
                # Check if the college name is continued on the NEXT row
                college_name = r[1].replace('\n', ' ').strip()
                if i + 1 < len(df):
                    next_r = df.iloc[i+1].astype(str).tolist()
                    # If next row has text in Name column but NO rank in SM column, it's a continuation
                    if next_r[1].strip() != "" and next_r[3].strip() == "":
                        college_name += " " + next_r[1].replace('\n', ' ').strip()

                # Build the record exactly as you want it
                record = {
                    "Year": 2025,
                    "Allotment": 1,
                    "Name of College": college_name,
                    "Branch": current_branch,
                    "SM": r[3], "EZ": r[4], "MU": r[5], "LA": r[6], "DV": r[7], 
                    "VK": r[8], "BH": r[9], "BX": r[10], "KN": r[11], "KU": r[12], 
                    "SC": r[13], "ST": r[14], "EW": r[15] if len(r) > 15 else "-",
                    "Other Categories": r[16] if len(r) > 16 else "-"
                }
                final_data.append(record)
                
    return pd.DataFrame(final_data)

# Run and Save
df_final = clean_data("p1_last_rank_final.pdf")
df_final.to_csv("keam_2025_database.csv", index=False)
print(f"Extraction complete! Created {len(df_final)} rows exactly like your sample.")