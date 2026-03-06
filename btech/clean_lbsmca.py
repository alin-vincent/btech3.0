import pandas as pd
import numpy as np

# Load the raw MCA file
input_file = 'MCA_FINAL_DB_READY_2025.csv'
output_file = 'lbs_mca_cleaned.csv'

print(f"Reading {input_file}...")
try:
    df = pd.read_csv(input_file, on_bad_lines='skip')
    
    # 1. Rename 'Course' to 'Branch' if present
    if 'Course' in df.columns:
        print("Renaming 'Course' column to 'Branch'...")
        df.rename(columns={'Course': 'Branch'}, inplace=True)
    
    # 2. Forward Fill College Names (Crucial step!)
    if 'College_Name' in df.columns:
        print("Forward-filling College Names...")
        df['College_Name'] = df['College_Name'].ffill()

    # 3. Clean Branch Column (Remove Numbers & NaNs)
    if 'Branch' in df.columns:
        print("Cleaning Branch column...")
        original_count = len(df)
        
        # Force string conversion
        df['Branch'] = df['Branch'].astype(str).str.strip()
        
        # Remove garbage
        df = df[~df['Branch'].str.contains(r'^\d+$', na=False)] # Remove "7023", etc.
        df = df[df['Branch'].str.lower() != 'nan']               # Remove "nan" strings
        df = df[df['Branch'].str.lower() != 'none']
        
        print(f"Removed {original_count - len(df)} garbage rows.")

    # 4. Ensure Rank Columns are Numeric
    rank_cols = ['SM', 'EZ', 'MU', 'LA', 'DV', 'VK', 'BH', 'BX', 'KN', 'KU', 'SC', 'ST']
    for col in rank_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(999999)

    # Save the cleaned file
    df.to_csv(output_file, index=False)
    print(f"Success! Cleaned data saved to '{output_file}'.")
    print(f"First 5 valid branches found: {df['Branch'].unique()[:5]}")

except Exception as e:
    print(f"Error cleaning data: {e}")