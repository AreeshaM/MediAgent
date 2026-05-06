import sys
sys.path.append('.')

from agents.data_agent import DataAgent
from agents.risk_agent import RiskAgent
from agents.llm_agent import LLMAgent
from agents.report_agent import ReportAgent

def run_pipeline(patient_data: dict):
    """
    Master pipeline — runs all 4 agents in sequence.
    Input  : patient data dictionary
    Output : PDF report path
    """
    print("=" * 50)
    print("   MEDIAGENT PIPELINE STARTED")
    print("=" * 50)

    # Agent 1 — Data
    data_agent = DataAgent()
    data_agent.run("data/diabetic_data.csv")
    print()

    # Agent 2 — Risk
    risk_agent = RiskAgent()
    risk_agent.load_model()
    risk_result = risk_agent.predict(patient_data)
    print()

    # Agent 3 — LLM
    llm_agent = LLMAgent()
    summary = llm_agent.generate_summary(patient_data, risk_result)
    print()

    # Agent 4 — Report
    report_agent = ReportAgent()
    report_path = report_agent.generate_report(
        patient_data, risk_result, summary
    )

    print()
    print("=" * 50)
    print("   PIPELINE COMPLETE!")
    print(f"   Report: {report_path}")
    print("=" * 50)
    return report_path


if __name__ == "__main__":
    # Sample patient
    patient = {
        'gender': 0,
        'age': 65,
        'time_in_hospital': 5,
        'num_lab_procedures': 45,
        'num_procedures': 1,
        'num_medications': 12,
        'number_outpatient': 0,
        'number_emergency': 2,
        'number_inpatient': 4,
        'number_diagnoses': 7,
        'race_Asian': False,
        'race_Caucasian': False,
        'race_Hispanic': False,
        'race_Other': False
    }

    run_pipeline(patient)