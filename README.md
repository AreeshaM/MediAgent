# MediAgent 
### Autonomous Clinical Decision Support System

A 4-agent AI pipeline that predicts hospital readmission risk,
explains predictions using SHAP, generates clinical summaries
via LLM, and produces downloadable PDF reports.

## Architecture
Patient Data → Data Agent → Risk Agent → LLM Agent → Report Agent → PDF
## Key Features
- XGBoost model trained on 101,766 diabetic patient records
- SHAP explainability identifies top risk factors per patient
- Groq LLM generates professional clinical summaries
- Auto-generated PDF reports for physicians
- Interactive Streamlit web interface

## Tech Stack
- Python, XGBoost, SHAP, Streamlit
- Groq API (Llama 3.3-70B)
- fpdf2, scikit-learn, pandas

## Results
- Model Accuracy: 89%
- Dataset: 101,766 records, 99,492 after cleaning
- Readmission Rate: 11.2%
- Top Risk Factor: number_inpatient

## Setup
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure