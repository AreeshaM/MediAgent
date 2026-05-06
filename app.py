import streamlit as st
import sys
import os
sys.path.append('.')

from agents.data_agent import DataAgent
from agents.risk_agent import RiskAgent
from agents.llm_agent import LLMAgent
from agents.report_agent import ReportAgent

# Page config
st.set_page_config(
    page_title="MediAgent",
    page_icon="🏥",
    layout="centered"
)

# Header
st.title(" MediAgent")
st.subheader("Autonomous Clinical Decision Support System")
st.markdown("---")

# Load model once
@st.cache_resource
def load_agents():
    risk_agent = RiskAgent()
    risk_agent.load_model()
    return risk_agent

risk_agent = load_agents()

# Patient Input Form
st.markdown("### Patient Information")

col1, col2 = st.columns(2)

with col1:
    age = st.selectbox("Age Group", [5,15,25,35,45,55,65,75,85,95],
                       index=7,
                       format_func=lambda x: f"{x-4}-{x+5} years")
    gender = st.selectbox("Gender", ["Female", "Male"])
    time_in_hospital = st.slider("Days in Hospital", 1, 14, 5)
    num_lab_procedures = st.slider("Lab Procedures", 1, 132, 45)

with col2:
    num_medications = st.slider("Number of Medications", 1, 81, 12)
    number_inpatient = st.slider("Previous Inpatient Visits", 0, 21, 2)
    number_emergency = st.slider("Emergency Visits", 0, 76, 1)
    number_diagnoses = st.slider("Number of Diagnoses", 1, 16, 7)

race = st.selectbox("Race", ["Caucasian", "AfricanAmerican", 
                               "Asian", "Hispanic", "Other"])

st.markdown("---")

# Run Pipeline Button
if st.button("Generate Risk Report", type="primary", use_container_width=True):

    with st.spinner("Running MediAgent pipeline..."):

        # Build patient dict
        patient_data = {
            'gender': 1 if gender == "Male" else 0,
            'age': age,
            'time_in_hospital': time_in_hospital,
            'num_lab_procedures': num_lab_procedures,
            'num_procedures': 1,
            'num_medications': num_medications,
            'number_outpatient': 0,
            'number_emergency': number_emergency,
            'number_inpatient': number_inpatient,
            'number_diagnoses': number_diagnoses,
            'race_Asian': race == "Asian",
            'race_Caucasian': race == "Caucasian",
            'race_Hispanic': race == "Hispanic",
            'race_Other': race == "Other"
        }

        # Agent 2 - Risk
        risk_result = risk_agent.predict(patient_data)

        # Agent 3 - LLM
        llm_agent = LLMAgent()
        summary = llm_agent.generate_summary(patient_data, risk_result)

        # Agent 4 - Report
        report_agent = ReportAgent()
        report_path = report_agent.generate_report(
            patient_data, risk_result, summary
        )

    # Show Results
    st.markdown("### Results")

    level = risk_result['risk_level']
    if "HIGH" in level:
        st.error(f"🔴 {level} — {risk_result['risk_percent']}")
    elif "MEDIUM" in level:
        st.warning(f"🟡 {level} — {risk_result['risk_percent']}")
    else:
        st.success(f"🟢 {level} — {risk_result['risk_percent']}")

    st.markdown("**Top Risk Factors:**")
    for i, factor in enumerate(risk_result['top_risk_factors'], 1):
        st.write(f"{i}. {factor}")

    st.markdown("**AI Clinical Summary:**")
    st.info(summary)

    # Download PDF
    with open(report_path, "rb") as f:
        st.download_button(
            label="Download PDF Report",
            data=f,
            file_name="mediagent_report.pdf",
            mime="application/pdf",
            use_container_width=True
        )