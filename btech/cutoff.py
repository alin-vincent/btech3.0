import pandas as pd
import os

def process_allotment_data():
    # Define file paths
    input_file = 'allotment_data12.csv'
    output_file = 'processed_cutoff.csv'

    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found!")
        return

    # Load the new allotment data
    # Headers: SlNo, ApplNo, Rank, College Name, Course Name, Alloted Category, Candidate Category, Remarks
    df = pd.read_csv(input_file)

    # Convert Rank to numeric, just in case there are non-numeric entries
    df['Rank'] = pd.to_numeric(df['Rank'], errors='coerce')
    df = df.dropna(subset=['Rank'])

    # Group by College, Course, and Category to find the Last Rank (Cutoff)
    # This replaces the old 1allotment20.csv summary format
    cutoff_df = df.groupby(['College Name', 'Course Name', 'Alloted Category'])['Rank'].max().reset_index()

    # Standardize column names for your Flask app
    cutoff_df.columns = ['College_Name', 'Branch', 'Category', 'Cutoff']

    # Save the processed data for the Flask app to use
    cutoff_df.to_csv(output_file, index=False)
    print(f"Successfully processed {input_file} into {output_file}")

if __name__ == "__main__":
    process_allotment_data()