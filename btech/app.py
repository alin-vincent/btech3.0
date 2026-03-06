




# from flask import Flask, render_template, request
# import pandas as pd
# import numpy as np
# import io

# app = Flask(__name__)

# # --- CONFIGURATION ---
# RAW_KEAM_FILE = 'combined_allotments.csv'
# MCA_FILE = 'MCA_FINAL_DB_READY_2025.csv'
# rank_cols = ['SM', 'EZ', 'MU', 'LA', 'DV', 'VK', 'BH', 'BX', 'KN', 'KU', 'SC', 'ST', 'EW']

# # --- 1. UNIFIED CLASSIFICATION & DISTRICT LOGIC ---
# def classify_college(row):
#     name = str(row['College_Name']).lower().strip()
    
#     # --- A. TYPE DETECTION ---
#     govt_keywords = [
#         'government', 'govt.', 'govt ', 'sreekaryam', 'ramavarmapuram', 
#         'rajiv gandhi', 'barton hill', 'painavu', 'kariavattom', 
#         'university college', 'university campus', 'college of engineering trivandrum'
#     ]
#     aided_keywords = ['aided', 'tkm college', 'mar athanasius', 'nss college', 'mahatma gandhi college']
#     cost_sharing_keywords = [
#         'vadakara', 'cherthala', 'poonjar', 'chengannur', 'thalassery', 
#         'kidangoor', 'perumon', 'pathanapuram', 'aranmula', 'kallooppara', 
#         'trikaripur', 'munnar', 'pala', 'attingal', 'karunagappally', 'punnapra'
#     ]

#     c_type = 'Self-Financing'
#     if any(k in name for k in govt_keywords): 
#         c_type = 'Government'
#     elif any(k in name for k in aided_keywords): 
#         c_type = 'Aided'
#     elif any(k in name for k in cost_sharing_keywords): 
#         c_type = 'Govt. Cost-Sharing'

#     # --- B. DISTRICT DETECTION ---
#     districts_map = {
#         'Thiruvananthapuram': ['sreekaryam', 'barton hill', 'pappanamcode', 'poojappura', 'kariavattom', 'attingal', 'muttathara', 'mar baselios', 'marian', 'mohandas', 'rajadhani', 'ace', 'john cox', 'st. thomas', 'trinity', 'muslim association', 'p a aziz', 'koonambaikulathamma'],
#         'Ernakulam': ['kothamangalam', 'rajagiri', 'fisat', 'mits', 'scms', 'viswajyothi', 'adi shankara', 'toc h', 'aisat', 'gurukulam', 'ilahia', 'k m e a', 'indira gandhi', 'jai bharath', 'mes college of engineering and technology', 'mgm', 'visat', 'madeit', 'model engineering'],
#         'Thrissur': ['ramavarmapuram', 'mannuthy', 'vidya', 'jyothi', 'sahrdaya', 'christ', 'universal', 'thejus', 'i e s', 'holy grace', 'malabar', 'royal', 'nirmala college of engineering', 'iccs'],
#         'Kollam': ['t k m', 'kottarakkara', 'karunagappally', 'perumon', 'pathanapuram', 'ukf', 'younus', 'baselios mathews', 'bishop jerome', 'musaliar', 'ayur'],
#         'Kottayam': ['rajiv gandhi', 'rit', 'saintgits', 'amal jyothi', 'palai', 'mangalam', 'kidangoor', 'poonjar', 'kottayam institute', 'gregorian', 'toms', 'pullarikunnu'],
#         'Palakkad': ['n s s', 'sreekrishnapuram', 'ahalia', 'jawaharlal', 'sreepathy', 'al-ameen'],
#         'Kozhikode': ['mukkam', 'vadakara', 'kmct', 'm-dit', 'awh'],
#         'Kannur': ['thalassery', 'vimal jyothi', 'payyanur', 'sree narayana guru college of engineering and technology'],
#         'Alappuzha': ['cherthala', 'chengannur', 'punnapra', 'sree buddha', 'mavelikkara', 'carmel', 'kvm'],
#         'Pathanamthitta': ['adoor', 'aranmula', 'kallooppara', 'mount zion'],
#         'Malappuram': ['tavanur', 'kuttippuram', 'perinthalmanna', 'eranad', 'veda vyasa', 'calicut university campus'],
#         'Idukki': ['kolahalamedu', 'munnar', 'al-azhar', 'mar baselios christian'],
#         'Kasaragod': ['trikaripur', 'lbs college of engineering'],
#         'Wayanad': ['wayanad']
#     }

#     found_dist = 'Other'
#     for dist, keywords in districts_map.items():
#         if any(key in name for key in keywords):
#             found_dist = dist
#             break
            
#     return pd.Series([c_type, found_dist])

# # --- 2. LOADER FOR KEAM ---
# def load_keam_data(file_path):
#     try:
#         with open(file_path, 'r', encoding='utf-8') as f:
#             lines = f.readlines()
#         fixed_lines = []
#         buffer = ""
#         for line in lines:
#             line = line.strip()
#             if not line: continue
#             if line.startswith(','):
#                 buffer += line 
#                 fixed_lines.append(buffer)
#                 buffer = "" 
#             else:
#                 if buffer: fixed_lines.append(buffer)
#                 buffer = line 
#         if buffer: fixed_lines.append(buffer)
        
#         df = pd.read_csv(io.StringIO("\n".join(fixed_lines)), on_bad_lines='skip')

#         if 'College' in df.columns: df.rename(columns={'College': 'College_Name'}, inplace=True)
#         if 'Course' in df.columns: df.rename(columns={'Course': 'Branch'}, inplace=True)

#         if 'Branch' in df.columns:
#             df['Branch'] = df['Branch'].astype(str).str.strip()
#             df = df[~df['Branch'].str.contains(r'^\d+$', na=False)]

#         for col in rank_cols:
#             if col in df.columns:
#                 df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

#         if not df.empty and 'College_Name' in df.columns:
#             df[['Type', 'District']] = df.apply(classify_college, axis=1)

#         return df
#     except FileNotFoundError:
#         print("KEAM File not found")
#         return pd.DataFrame()

# # --- 3. LOADER FOR MCA ---
# def load_mca_data(file_path):
#     try:
#         df = pd.read_csv(file_path, on_bad_lines='skip')
#         if 'Quota' in df.columns and 'Rank' in df.columns and 'College' in df.columns:
#             df['Rank'] = pd.to_numeric(df['Rank'], errors='coerce').fillna(0)
#             pivot_df = df.pivot_table(index='College', columns='Quota', values='Rank', aggfunc='max').reset_index()
#             pivot_df.rename(columns={'College': 'College_Name'}, inplace=True)
#             pivot_df['Branch'] = 'MCA (General)'
#             pivot_df = pivot_df.fillna(0)
#             pivot_df[['Type', 'District']] = pivot_df.apply(classify_college, axis=1)
#             return pivot_df
#     except FileNotFoundError:
#         print("MCA File not found")
#     return pd.DataFrame()

# # --- INITIALIZATION ---
# df_full = load_keam_data(RAW_KEAM_FILE)
# df_mca = load_mca_data(MCA_FILE)

# if df_mca.empty: 
#     df_mca = pd.DataFrame(columns=['College_Name', 'Branch', 'Type', 'District'] + rank_cols)

# @app.route('/')
# def home():
#     branches, districts, types = [], [], []
#     if not df_full.empty:
#         branches = sorted(df_full['Branch'].dropna().unique())
#         districts = sorted(df_full['District'].dropna().unique())
#         types = sorted(df_full['Type'].dropna().unique())
#     return render_template('index.html', branches=branches, districts=districts, types=types, categories=rank_cols)

# @app.route('/predict', methods=['POST'])
# def predict():
#     exam_type = request.form.get('exam_type')
#     try: user_rank = int(request.form.get('rank', 0))
#     except: user_rank = 0
#     user_cat = request.form.get('category')
#     user_branch = request.form.get('branch')
#     filter_dist = request.form.get('district')
#     filter_type = request.form.get('type')

#     active_df = df_mca if exam_type == 'LBS_MCA' else df_full

#     if user_cat not in active_df.columns:
#         return render_template('results.html', colleges=[], error=f"Category '{user_cat}' not found.")

#     if exam_type == 'LBS_MCA':
#         mask = (active_df[user_cat] > 0)
#         display_branch = "MCA (General)"
#     else:
#         mask = (active_df['Branch'] == user_branch) & (active_df[user_cat] > 0)
#         display_branch = user_branch

#     if filter_dist and filter_dist != 'All':
#         mask = mask & (active_df['District'] == filter_dist)
#     if filter_type and filter_type != 'All':
#         mask = mask & (active_df['Type'] == filter_type)

#     results = active_df[mask].copy()

#     def calculate_chance(cutoff, rank):
#         if cutoff == 0: return 0
#         ratio = (cutoff - rank) / cutoff
#         if ratio >= 0:
#             prob = 85 + (ratio * (14.9 / 0.20))
#             return round(min(99.9, prob), 1)
#         if ratio < 0 and ratio >= -0.15:
#             prob = 85 + (ratio * (75 / 0.15))
#             return round(max(0, prob), 1)
#         return 0

#     if not results.empty:
#         results['probability'] = results[user_cat].apply(lambda x: calculate_chance(x, user_rank))
        
#         # --- UPDATED SORTING LOGIC ---
#         # We sort by the category cutoff (ascending) so the most competitive colleges appear first
#         results = results.sort_values(by=[user_cat], ascending=[True])

#     return render_template('results.html', colleges=results.to_dict('records'), rank=user_rank, cat=user_cat, branch=display_branch)

# if __name__ == '__main__':
#     app.run(debug=True)


from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import io
import os

app = Flask(__name__)

# --- CONFIGURATION ---
# Using your new student-wise allotment file
RAW_KEAM_FILE = 'keam_master_allotment_1_to_4.csv'
MCA_FILE = 'MCA_FINAL_DB_READY_2025.csv'
rank_cols = ['SM', 'EZ', 'MU', 'LA', 'DV', 'VK', 'BH', 'BX', 'KN', 'KU', 'SC', 'ST', 'EW']

# --- 1. UNIFIED CLASSIFICATION & DISTRICT LOGIC ---
def classify_college(row):
    # Use 'College_Name' which we create during the load process
    name = str(row['College_Name']).lower().strip()
    
    govt_keywords = ['government', 'govt.', 'govt ', 'sreekaryam', 'ramavarmapuram', 'barton hill', 'painavu', 'kariavattom', 'university college', 'college of engineering trivandrum']
    aided_keywords = ['aided', 'tkm college', 'mar athanasius', 'nss college', 'mahatma gandhi college']
    cost_sharing_keywords = ['vadakara', 'cherthala', 'poonjar', 'chengannur', 'thalassery', 'kidangoor', 'perumon', 'pathanapuram', 'aranmula', 'kallooppara', 'trikaripur', 'munnar', 'pala', 'attingal', 'karunagappally', 'punnapra']

    c_type = 'Self-Financing'
    if any(k in name for k in govt_keywords): c_type = 'Government'
    elif any(k in name for k in aided_keywords): c_type = 'Aided'
    elif any(k in name for k in cost_sharing_keywords): c_type = 'Govt. Cost-Sharing'

    districts_map = {
        'Thiruvananthapuram': ['sreekaryam', 'barton hill', 'pappanamcode', 'poojappura', 'kariavattom', 'attingal', 'muttathara', 'mar baselios', 'marian', 'mohandas', 'rajadhani', 'ace', 'john cox', 'st. thomas', 'trinity', 'muslim association', 'p a aziz', 'koonambaikulathamma'],
        'Ernakulam': ['kothamangalam', 'rajagiri', 'fisat', 'mits', 'scms', 'viswajyothi', 'adi shankara', 'toc h', 'aisat', 'gurukulam', 'ilahia', 'k m e a', 'indira gandhi', 'jai bharath', 'mes college of engineering and technology', 'mgm', 'visat', 'madeit', 'model engineering'],
        'Thrissur': ['ramavarmapuram', 'mannuthy', 'vidya', 'jyothi', 'sahrdaya', 'christ', 'universal', 'thejus', 'i e s', 'holy grace', 'malabar', 'royal', 'nirmala college of engineering', 'iccs'],
        'Kollam': ['t k m', 'kottarakkara', 'karunagappally', 'perumon', 'pathanapuram', 'ukf', 'younus', 'baselios mathews', 'bishop jerome', 'musaliar', 'ayur'],
        'Kottayam': ['rit', 'saintgits', 'amal jyothi', 'palai', 'mangalam', 'kidangoor', 'poonjar', 'kottayam institute', 'gregorian', 'toms'],
        'Palakkad': ['n s s', 'sreekrishnapuram', 'ahalia', 'jawaharlal', 'sreepathy', 'al-ameen'],
        'Kozhikode': ['mukkam', 'vadakara', 'kmct', 'm-dit', 'awh'],
        'Kannur': ['thalassery', 'vimal jyothi', 'payyanur', 'sree narayana guru'],
        'Alappuzha': ['cherthala', 'chengannur', 'punnapra', 'sree buddha', 'mavelikkara'],
        'Pathanamthitta': ['adoor', 'aranmula', 'kallooppara', 'mount zion'],
        'Malappuram': ['tavanur', 'kuttippuram', 'perinthalmanna', 'eranad', 'veda vyasa'],
        'Idukki': ['munnar', 'al-azhar', 'mar baselios christian'],
        'Kasaragod': ['trikaripur', 'lbs college'],
        'Wayanad': ['wayanad']
    }

    found_dist = 'Other'
    for dist, keywords in districts_map.items():
        if any(key in name for key in keywords):
            found_dist = dist
            break
            
    return pd.Series([c_type, found_dist])

# --- 2. UPDATED LOADER FOR STUDENT-WISE DATA ---
def load_keam_data(file_path):
    if not os.path.exists(file_path):
        print(f"File {file_path} not found")
        return pd.DataFrame()
    try:
        # Load the raw student list
        df = pd.read_csv(file_path)
        
        # Cleanup Rank
        df['Rank'] = pd.to_numeric(df['Rank'], errors='coerce')
        df = df.dropna(subset=['Rank'])

        # TRANSFORMATION: Pivot the data to find the Last Rank (Cutoff) per category
        # Your CSV uses 'College', 'Course', and 'Seat SeatType' (or 'Seat Type')
        # We find the MAX rank for each combination
        
        # Use 'Seat SeatType' or 'Seat Type' based on your provided snippet
        category_col = 'Seat SeatType' if 'Seat SeatType' in df.columns else 'Seat Type'
        
        pivot_df = df.pivot_table(
            index=['College', 'Course'],
            columns=category_col,
            values='Rank',
            aggfunc='max'
        ).reset_index()

        # Rename to match predictor standard
        pivot_df.rename(columns={'College': 'College_Name', 'Course': 'Branch'}, inplace=True)

        # Fill missing category columns with 0
        for col in rank_cols:
            if col not in pivot_df.columns:
                pivot_df[col] = 0
            else:
                pivot_df[col] = pivot_df[col].fillna(0)

        # Apply District/Type classification
        if not pivot_df.empty:
            pivot_df[['Type', 'District']] = pivot_df.apply(classify_college, axis=1)

        return pivot_df
    except Exception as e:
        print(f"Error loading KEAM data: {e}")
        return pd.DataFrame()

# --- 3. LOADER FOR MCA ---
def load_mca_data(file_path):
    if not os.path.exists(file_path):
        return pd.DataFrame()
    try:
        df = pd.read_csv(file_path, on_bad_lines='skip')
        if 'Quota' in df.columns and 'Rank' in df.columns and 'College' in df.columns:
            df['Rank'] = pd.to_numeric(df['Rank'], errors='coerce').fillna(0)
            pivot_df = df.pivot_table(index='College', columns='Quota', values='Rank', aggfunc='max').reset_index()
            pivot_df.rename(columns={'College': 'College_Name'}, inplace=True)
            pivot_df['Branch'] = 'MCA (General)'
            pivot_df = pivot_df.fillna(0)
            pivot_df[['Type', 'District']] = pivot_df.apply(classify_college, axis=1)
            return pivot_df
    except:
        return pd.DataFrame()

# --- INITIALIZATION ---
df_full = load_keam_data(RAW_KEAM_FILE)
df_mca = load_mca_data(MCA_FILE)

if df_mca.empty: 
    df_mca = pd.DataFrame(columns=['College_Name', 'Branch', 'Type', 'District'] + rank_cols)

@app.route('/')
def home():
    branches, districts, types = [], [], []
    if not df_full.empty:
        branches = sorted(df_full['Branch'].dropna().unique())
        districts = sorted(df_full['District'].dropna().unique())
        types = sorted(df_full['Type'].dropna().unique())
    return render_template('index.html', branches=branches, districts=districts, types=types, categories=rank_cols)

@app.route('/predict', methods=['POST'])
def predict():
    exam_type = request.form.get('exam_type')
    try: user_rank = int(request.form.get('rank', 0))
    except: user_rank = 0
    user_cat = request.form.get('category')
    user_branch = request.form.get('branch')
    filter_dist = request.form.get('district')
    filter_type = request.form.get('type')

    active_df = df_mca if exam_type == 'LBS_MCA' else df_full

    if user_cat not in active_df.columns:
        return render_template('results.html', colleges=[], error=f"Category '{user_cat}' not found.")

    if exam_type == 'LBS_MCA':
        mask = (active_df[user_cat] > 0)
        display_branch = "MCA (General)"
    else:
        mask = (active_df['Branch'] == user_branch) & (active_df[user_cat] > 0)
        display_branch = user_branch

    if filter_dist and filter_dist != 'All':
        mask = mask & (active_df['District'] == filter_dist)
    if filter_type and filter_type != 'All':
        mask = mask & (active_df['Type'] == filter_type)

    results = active_df[mask].copy()

    def calculate_chance(cutoff, rank):
        if cutoff == 0: return 0
        ratio = (cutoff - rank) / cutoff
        if ratio >= 0:
            prob = 85 + (ratio * (14.9 / 0.20))
            return round(min(99.9, prob), 1)
        if ratio < 0 and ratio >= -0.15:
            prob = 85 + (ratio * (75 / 0.15))
            return round(max(0, prob), 1)
        return 0

    if not results.empty:
        results['probability'] = results[user_cat].apply(lambda x: calculate_chance(x, user_rank))
        results = results.sort_values(by=[user_cat], ascending=[True])

    return render_template('results.html', colleges=results.to_dict('records'), rank=user_rank, cat=user_cat, branch=display_branch)

if __name__ == '__main__':
    app.run(debug=True)