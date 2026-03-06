import pandas as pd

# This script adds the "District" column which is required for your filter
DISTRICT_MAP = {
    'KKE': 'Kozhikode', 'TVE': 'Thiruvananthapuram', 'RET': 'Ernakulam',
    'KCT': 'Malappuram', 'MAC': 'Ernakulam', 'AAE': 'Idukki',
    'ATP': 'Palakkad', 'CCV': 'Malappuram', 'CEN': 'Kannur',
    'GIK': 'Kottayam', 'IGW': 'Ernakulam', 'JBT': 'Ernakulam',
    'MCE': 'Thiruvananthapuram', 'MCT': 'Thiruvananthapuram', 'MEC': 'Thrissur',
    'MGE': 'Ernakulam', 'MHP': 'Thiruvananthapuram', 'MLM': 'Kottayam',
    'PAA': 'Thiruvananthapuram', 'SNG': 'Ernakulam', 'VAS': 'Thrissur',
    'VPE': 'Alappuzha', 'TCR': 'Thrissur', 'KNR': 'Kannur',
    'KTE': 'Kottayam', 'NSS': 'Palakkad', 'PKD': 'Palakkad',
    'TKM': 'Kollam', 'TRV': 'Thiruvananthapuram', 'AEC': 'Pathanamthitta',
    'CEM': 'Thiruvananthapuram', 'KGR': 'Kottayam', 'KSD': 'Kasaragod',
    'LBT': 'Thiruvananthapuram', 'PEC': 'Kollam', 'PRP': 'Alappuzha',
    'TKR': 'Kasaragod', 'TLY': 'Kannur', 'VDA': 'Kozhikode', 'IDK': 'Idukki', 'WYD': 'Wayanad'
}

# 1. Load the raw data you already extracted
df = pd.read_csv('keam_2025_database.csv')

# 2. Map codes to Districts
df['District'] = df['College_Code'].map(DISTRICT_MAP).fillna('Other')

# 3. Create the final file that app.py is looking for
df.to_csv('keam_2025_final.csv', index=False)
print("Success! Created keam_2025_final.csv with District info.")