import pandas as pd
import sys
sys.path.append('.')
from utils.data_cleaner import load_and_clean_data

class DataAgent:
    """
    Agent 1: Data Agent
    Kaam: Patient data lo, clean karo, ready karo
    """
    
    def __init__(self):
        self.name = "Data Agent"
        self.data = None
    
    def run(self, filepath):
        print(f"[{self.name}] Kaam shuru...")
        
        # Data load aur clean karo
        self.data = load_and_clean_data(filepath)
        
        # Race dummies banao
        self.data = pd.get_dummies(
            self.data, 
            columns=['race'], 
            drop_first=True
        )
        
        print(f"[{self.name}] Complete! {len(self.data)} records ready.")
        return self.data

if __name__ == "__main__":
    agent = DataAgent()
    df = agent.run("data/diabetic_data.csv")
    print(df.head())