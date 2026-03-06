import pandas as pd

# Define the file paths
file1 = r'C:\Users\alinv\btech and lbs versioncontrol\btech3.0\btech\keam_phase1_allotment.csv'
file2 = r'C:\Users\alinv\btech and lbs versioncontrol\btech3.0\btech\keam_phase2_allotment.csv'
file3 = r'C:\Users\alinv\btech and lbs versioncontrol\btech3.0\btech\combined_allotments34.csv'

# 1. Load the datasets
df1 = pd.read_csv(file1)
df2 = pd.read_csv(file2)
df3 = pd.read_csv(file3)

# 2. Define the Standard Column Mapping
# This ensures that "College Name" in Phase 1/2 matches "College" in the combined file
rename_map = {
    'SlNo': 'Sl.No',
    'College Name': 'College',
    'Course Name': 'Course',
    'Seat SeatType': 'Seat Type'
}

# Apply renames
df1 = df1.rename(columns=rename_map)
df2 = df2.rename(columns=rename_map)
df3 = df3.rename(columns=rename_map)

# 3. Add Phase identification to the first two files
df1['Phase'] = 'Phase 1'
df2['Phase'] = 'Phase 2'
# df3 already has a 'Phase' column (Phase 3 / Phase 4)

# 4. Standardize Columns List
# We want to keep these specific columns in this order
columns_to_keep = [
    'Sl.No', 'ApplNo', 'Rank', 'Candidate Category', 
    'College', 'Course', 'Seat Type', 'Remarks', 'Phase'
]

# Ensure 'Remarks' exists in Phase 1 & 2 (it will be empty/NaN)
for df in [df1, df2]:
    if 'Remarks' not in df.columns:
        df['Remarks'] = ''

# 5. Concatenate (Stack) them
# We filter to keep only the standard columns defined above
master_df = pd.concat([
    df1[columns_to_keep], 
    df2[columns_to_keep], 
    df3[columns_to_keep]
], ignore_index=True)

# 6. Final Data Cleaning
# Convert ApplNo and Rank to integers (removing the .0 if they were floats)
master_df['ApplNo'] = pd.to_numeric(master_df['ApplNo'], errors='coerce')
master_df['Rank'] = pd.to_numeric(master_df['Rank'], errors='coerce')

# 7. Save the final dataset
output_path = r'C:\Users\alinv\btech and lbs versioncontrol\btech3.0\btech\keam_master_allotment_1_to_4.csv'
master_df.to_csv(output_path, index=False)

print(f"Master dataset created successfully with {len(master_df)} rows!")
print(f"Saved to: {output_path}")