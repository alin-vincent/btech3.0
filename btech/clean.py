import pandas as pd
import re

def clean_keam_data(data_source, is_file=True):
    """
    Cleans KEAM allotment text.
    :param data_source: Path to the .txt file OR the raw string itself.
    :param is_file: Set to True if providing a path, False if providing raw text.
    """
    if is_file:
        with open(data_source, 'r', encoding='utf-8') as f:
            raw_text = f.read()
    else:
        raw_text = data_source

    # 1. PRE-PROCESS: Fix multiline college names/branches
    # Removes newlines that are immediately preceded or followed by text but NOT a year
    # This keeps "Mar Athanasius\nCollege" together as "Mar Athanasius College"
    text = re.sub(r'(?<!\d{4})\n(?!\d{4})', ' ', raw_text)

    lines = text.strip().split('\n')
    cleaned_rows = []

    for line in lines:
        line = line.strip()
        if not line or "Year,Allotment" in line:  # Skip empty or header lines
            continue

        # Split by comma but handle quotes
        # We use a regex to split by commas that aren't inside quotes
        parts = re.findall(r'(?:(?<=\,)|(?<=^))\s*("(?:[^"]*)"|[^,]*)\s*(?=\,|$)', line)
        
        # Clean quotes and extra whitespace from each cell
        parts = [p.strip().replace('"', '') for p in parts]
        
        if len(parts) > 5:
            cleaned_rows.append(parts)

    # 2. DEFINE STRUCTURE
    columns = [
        "Year", "Allotment", "College", "Branch", "SM", "EZ", "MU", 
        "LA", "DV", "VK", "BH", "BX", "KN", "KU", "SC", "ST", "EW", "Others"
    ]

    df = pd.DataFrame(cleaned_rows)

    # Handle cases where rows have different lengths by truncating/padding
    if df.shape[1] > len(columns):
        df = df.iloc[:, :len(columns)]
    df.columns = columns[:df.shape[1]]

    # 3. TYPE CONVERSION
    # Convert rank columns to numeric (coerce errors will turn '-' or empty to NaN)
    rank_cols = ["SM", "EZ", "MU", "LA", "DV", "VK", "BH", "BX", "KN", "KU", "SC", "ST", "EW"]
    for col in rank_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col].astype(str).str.replace(r'[^0-9]', '', regex=True), errors='coerce')

    return df

# --- PLACE FILENAME HERE ---
filename = "keam_2025_final.csv" 

try:
    # If you have the data in a file:
    df = clean_keam_data(filename, is_file=True)
    
    # Save to CSV for Excel/Analysis
    df.to_csv("cleaned_keam_2025.csv", index=False)
    
    print("Cleaned Data Preview:")
    print(df.head())
    print(f"\nSuccessfully cleaned {len(df)} rows.")

except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found. Please check the path.")