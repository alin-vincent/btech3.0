import pandas as pd

# Load the datasets
df_phase3 = pd.read_csv(r'C:\Users\alinv\btech and lbs versioncontrol\btech3.0\keam_results.csv')
df_stray = pd.read_csv(r'C:\Users\alinv\btech and lbs versioncontrol\btech3.0\btech\allotment_data12.csv')

# 1. Standardize Column Names
# We map the Stray Allotment column names to match Phase 3
mapping = {
    'SlNo': 'Sl.No',
    'College Name': 'College',
    'Course Name': 'Course',
    'Alloted Category': 'Seat Type',
    'Candidate Category': 'Candidate Category' # This might need swapping depending on data content
}
df_stray = df_stray.rename(columns=mapping)

# 2. Add a 'Phase' column to distinguish the data sources
df_phase3['Phase'] = 'Phase 3'
df_stray['Phase'] = 'Stray'

# 3. Combine them
combined_df = pd.concat([df_phase3, df_stray], ignore_index=True)

# Save the result
combined_df.to_csv('combined_allotments.csv', index=False)
print("Datasets stacked successfully.")