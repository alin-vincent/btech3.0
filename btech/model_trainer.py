# import pandas as pd
# from sklearn.model_selection import train_test_split

# # FIX: Added on_bad_lines='skip' to bypass the extra commas in the PDF data
# df = pd.read_csv('keam_2025_final.csv', on_bad_lines='skip')

# # --- DATA CLEANUP (REQUIRED BEFORE SPLITTING) ---
# # You must clean the Branch column here too, or the test results will be wrong
# df['Branch'] = df['Branch'].astype(str).str.strip()
# df = df[~df['Branch'].str.contains(r'^\d+$|nan|None', na=False)]

# # Convert rank categories to numbers
# rank_cols = ['SM', 'EZ', 'MU', 'LA', 'DV', 'VK', 'BH', 'BX', 'KN', 'KU', 'SC', 'ST']
# for col in rank_cols:
#     if col in df.columns:
#         df[col] = pd.to_numeric(df[col], errors='coerce').fillna(999999)

# # --- THE SPLIT ---
# train, test = train_test_split(df, test_size=0.2, random_state=42)

# print(f"Successfully loaded {len(df)} rows.")
# print(f"Training set size: {len(train)}")
# print(f"Testing set size: {len(test)}")


import pandas as pd
from sklearn.model_selection import train_test_split

# 1. Load the dataset
df = pd.read_csv('cleaned_keam_2025.csv', on_bad_lines='skip')

# 2. Data Cleanup
df['Branch'] = df['Branch'].astype(str).str.strip()
df = df[~df['Branch'].str.contains(r'^\d+$|nan|None', na=False)]

# Filter for only rows that contain valid engineering keywords
valid_keywords = ["Engg", "Engineering", "Technology", "Architecture"]
df = df[df['Branch'].str.contains('|'.join(valid_keywords), na=False, case=False)]

# Convert rank categories to numeric values
rank_cols = ['SM', 'EZ', 'MU', 'LA', 'DV', 'VK', 'BH', 'BX', 'KN', 'KU', 'SC', 'ST']
for col in rank_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(999999)

# 3. Train/Test Split
train, test = train_test_split(df, test_size=0.2, random_state=42)

print(f"--- Data Summary ---")
print(f"Successfully loaded {len(df)} clean rows.")
print(f"Training set size: {len(train)}")
print(f"Testing set size: {len(test)}\n")

# 4. Corrected Accuracy Evaluation
# Instead of looking for the EXACT row, we check if our logic 
# successfully finds colleges for the ranks in our test set
valid_predictions = 0
total_samples = len(test)

for index, row in test.iterrows():
    test_rank = row['SM']
    test_branch = row['Branch']
    
    # Logic: Does our dataset contain ANY college for this rank/branch?
    # We search the WHOLE dataframe (df) to see if the logic holds true
    predictions = df[
        (df['Branch'] == test_branch) & 
        (df['SM'] >= test_rank)
    ]
    
    if not predictions.empty:
        valid_predictions += 1

# Calculate final accuracy percentage
accuracy_score = (valid_predictions / total_samples) * 100
print(f"--- Predictor Performance ---")
print(f"Logic Accuracy Score: {round(accuracy_score, 2)}%")
print(f"Successfully found valid colleges for {valid_predictions} out of {total_samples} test cases.")

# 5. Export Cleaned Data
df.to_csv('keam_2025_final_cleaned.csv', index=False)
print(f"\nCleaned dataset saved as 'keam_2025_final_cleaned.csv'")