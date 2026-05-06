import pandas as pd
import numpy as np

def load_and_clean_data(filepath):
    print("Data load ho rahi hai...")
    df = pd.read_csv(filepath)
    
    print(f"Total records: {len(df)}")
    print(f"Total columns: {len(df.columns)}")
    
    df.replace('?', np.nan, inplace=True)
    
    important_cols = [
        'race', 'gender', 'age', 'time_in_hospital',
        'num_lab_procedures', 'num_procedures',
        'num_medications', 'number_outpatient',
        'number_emergency', 'number_inpatient',
        'number_diagnoses', 'readmitted'
    ]
    df = df[important_cols]
    
    df['readmitted'] = df['readmitted'].apply(
        lambda x: 1 if x == '<30' else 0
    )
    
    df = df[df['gender'] != 'Unknown/Invalid']
    
    before = len(df)
    df.dropna(inplace=True)
    after = len(df)
    print(f"Removed {before - after} rows with missing values")
    
    age_map = {
        '[0-10)': 5, '[10-20)': 15, '[20-30)': 25,
        '[30-40)': 35, '[40-50)': 45, '[50-60)': 55,
        '[60-70)': 65, '[70-80)': 75, '[80-90)': 85,
        '[90-100)': 95
    }
    df['age'] = df['age'].map(age_map)
    df['gender'] = df['gender'].map({'Male': 1, 'Female': 0})
    
    print(f"Clean data ready! Total records: {len(df)}")
    print(f"Readmission rate: {df['readmitted'].mean()*100:.1f}%")
    
    return df

if __name__ == "__main__":
    df = load_and_clean_data("data/diabetic_data.csv")
    df.to_csv("data/clean_data.csv", index=False)
    print("Clean data save ho gaya!")
    print(df.head())