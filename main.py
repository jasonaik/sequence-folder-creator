import os
import pandas as pd
import openpyxl

def read_file(file_path):
    """Reads the content of a file and returns it as a string."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"The file at {file_path} does not exist.")
    
    with open(file_path, 'r') as file:
        df = pd.read_excel(file_path)
    
    return df

if __name__ == "__main__":
    plasmid_excel = "plasmids-cloned.xlsx"
    sequences_directory = f"{os.getcwd()}/sequences"
    
    df = read_file(plasmid_excel)
    
    for row in df.iterrows():
        plasmid_name = row[1].iloc[0]
        if pd.isna(plasmid_name):
            continue
        try:
            os.mkdir(f"{sequences_directory}/{plasmid_name}")
        except FileExistsError as e:
            pass

