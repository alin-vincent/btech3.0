import pandas as pd

df_p3 = pd.read_csv(r'C:\Users\alinv\btech and lbs versioncontrol\btech3.0\keam_results.csv')
df_stray = pd.read_csv(r'C:\Users\alinv\btech and lbs versioncontrol\btech3.0\btech\allotment_data12.csv')

# Merge on Application Number
# suffixes help distinguish which column belongs to which phase
comparison_df = pd.merge(
    df_p3, 
    df_stray, 
    on='ApplNo', 
    how='outer', 
    suffixes=('_Phase3', '_Stray')
)

comparison_df.to_csv('allotment_comparison.csv', index=False)
print("Comparison file created.")