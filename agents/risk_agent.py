import pickle
import numpy as np
import pandas as pd
import shap

class RiskAgent:
    """
    Agent 2: Risk Assessment Agent
    Responsibility: Load trained model, predict readmission risk,
    generate SHAP explanation for each patient.
    """

    def __init__(self):
        self.name = "Risk Agent"
        self.model = None
        self.feature_names = None
        self.explainer = None

    def load_model(self):
        print(f"[{self.name}] Loading trained model...")
        with open("models/risk_model.pkl", "rb") as f:
            self.model = pickle.load(f)
        with open("models/feature_names.pkl", "rb") as f:
            self.feature_names = pickle.load(f)
        self.explainer = shap.TreeExplainer(self.model)
        print(f"[{self.name}] Model loaded successfully.")

    def predict(self, patient_data: dict):
        """
        Takes a single patient dict, returns risk score + top risk factors.
        """
        # Convert to DataFrame
        df = pd.DataFrame([patient_data])

        # Align columns with training features
        df = df.reindex(columns=self.feature_names, fill_value=0)

        # Predict probability
        risk_score = self.model.predict_proba(df)[0][1]

        # SHAP explanation
        shap_values = self.explainer.shap_values(df)[0]

        # Top 3 risk factors
        shap_df = pd.DataFrame({
            'feature': self.feature_names,
            'shap_value': shap_values
        }).sort_values('shap_value', ascending=False)

        top_factors = shap_df.head(3)['feature'].tolist()

        result = {
            'risk_score': round(float(risk_score), 4),
            'risk_percent': f"{risk_score * 100:.1f}%",
            'risk_level': self._get_risk_level(risk_score),
            'top_risk_factors': top_factors
        }

        print(f"[{self.name}] Risk Score: {result['risk_percent']} ({result['risk_level']})")
        print(f"[{self.name}] Top Risk Factors: {top_factors}")

        return result

    def _get_risk_level(self, score):
        if score >= 0.7:
            return "HIGH RISK"
        elif score >= 0.4:
            return "MEDIUM RISK"
        else:
            return "LOW RISK"


if __name__ == "__main__":
    # Test with a sample patient
    sample_patient = {
        'gender': 1,
        'age': 75,
        'time_in_hospital': 8,
        'num_lab_procedures': 60,
        'num_procedures': 2,
        'num_medications': 18,
        'number_outpatient': 0,
        'number_emergency': 1,
        'number_inpatient': 3,
        'number_diagnoses': 9,
        'race_Asian': False,
        'race_Caucasian': True,
        'race_Hispanic': False,
        'race_Other': False
    }

    agent = RiskAgent()
    agent.load_model()
    result = agent.predict(sample_patient)

    print("\n--- FINAL RESULT ---")
    print(f"Risk Score   : {result['risk_percent']}")
    print(f"Risk Level   : {result['risk_level']}")
    print(f"Top Factors  : {result['top_risk_factors']}")