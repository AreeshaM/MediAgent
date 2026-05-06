import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

class LLMAgent:
    """
    Agent 3: LLM Agent
    Responsibility: Take risk analysis results and generate
    a clear, human-readable clinical summary using Groq AI.
    """

    def __init__(self):
        self.name = "LLM Agent"
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def generate_summary(self, patient_data: dict, risk_result: dict) -> str:
        print(f"[{self.name}] Generating clinical summary...")

        prompt = f"""
You are a clinical decision support AI assistant.
A patient has been analyzed by an ML model. Generate a clear, 
professional clinical summary for the attending physician.

PATIENT INFORMATION:
- Age: {patient_data.get('age')} years
- Gender: {'Male' if patient_data.get('gender') == 1 else 'Female'}
- Days in Hospital: {patient_data.get('time_in_hospital')}
- Number of Medications: {patient_data.get('num_medications')}
- Previous Inpatient Visits: {patient_data.get('number_inpatient')}
- Emergency Visits: {patient_data.get('number_emergency')}
- Number of Diagnoses: {patient_data.get('number_diagnoses')}

ML MODEL PREDICTION:
- Readmission Risk Score: {risk_result.get('risk_percent')}
- Risk Level: {risk_result.get('risk_level')}
- Top Risk Factors: {', '.join(risk_result.get('top_risk_factors', []))}

Write a concise clinical summary (3-4 sentences) that:
1. States the risk level clearly
2. Explains the top contributing factors
3. Gives one actionable recommendation for the physician
Keep it professional and evidence-based.
"""

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            max_tokens=300,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        summary = response.choices[0].message.content
        print(f"[{self.name}] Summary generated successfully.")
        return summary


if __name__ == "__main__":
    sample_patient = {
        'gender': 1,
        'age': 75,
        'time_in_hospital': 8,
        'num_medications': 18,
        'number_inpatient': 3,
        'number_emergency': 1,
        'number_diagnoses': 9,
    }

    sample_risk = {
        'risk_percent': '21.6%',
        'risk_level': 'LOW RISK',
        'top_risk_factors': [
            'number_inpatient',
            'time_in_hospital',
            'number_emergency'
        ]
    }

    agent = LLMAgent()
    summary = agent.generate_summary(sample_patient, sample_risk)

    print("\n--- CLINICAL SUMMARY ---")
    print(summary)