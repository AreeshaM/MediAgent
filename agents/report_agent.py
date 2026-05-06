from fpdf import FPDF
from datetime import datetime
import os

class ReportAgent:
    """
    Agent 4: Report Agent
    Responsibility: Generate a professional PDF report
    combining patient data, risk analysis, and clinical summary.
    """

    def __init__(self):
        self.name = "Report Agent"
        os.makedirs("reports", exist_ok=True)

    def generate_report(self, patient_data, risk_result, clinical_summary):
        print(f"[{self.name}] Generating PDF report...")

        pdf = FPDF()
        pdf.add_page()

        # Header
        pdf.set_fill_color(30, 90, 160)
        pdf.rect(0, 0, 210, 30, 'F')
        pdf.set_font("Helvetica", "B", 20)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 18, "MediAgent", ln=True, align="C")
        pdf.set_font("Helvetica", "", 10)
        pdf.cell(0, 8, "Autonomous Clinical Decision Support System",
                 ln=True, align="C")

        pdf.ln(12)
        pdf.set_text_color(0, 0, 0)

        # Date
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(120, 120, 120)
        pdf.cell(
            0, 6,
            f"Generated: {datetime.now().strftime('%B %d, %Y  %H:%M')}",
            ln=True, align="R"
        )
        pdf.ln(4)

        # Patient Info
        self._section_title(pdf, "Patient Information")
        info = [
            ("Age",              f"{patient_data.get('age')} years"),
            ("Gender",           "Male" if patient_data.get("gender") == 1
                                 else "Female"),
            ("Days in Hospital", str(patient_data.get("time_in_hospital"))),
            ("Medications",      str(patient_data.get("num_medications"))),
            ("Prior Admissions", str(patient_data.get("number_inpatient"))),
            ("Emergency Visits", str(patient_data.get("number_emergency"))),
            ("No. of Diagnoses", str(patient_data.get("number_diagnoses"))),
        ]
        self._info_table(pdf, info)

        # Risk Assessment
        pdf.ln(4)
        self._section_title(pdf, "Risk Assessment")

        level = risk_result.get("risk_level", "")
        if "HIGH" in level:
            pdf.set_fill_color(220, 50, 50)
        elif "MEDIUM" in level:
            pdf.set_fill_color(230, 150, 0)
        else:
            pdf.set_fill_color(40, 160, 80)

        pdf.set_font("Helvetica", "B", 13)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(
            0, 12,
            f"  {level}   -   {risk_result.get('risk_percent')}",
            ln=True, fill=True
        )
        pdf.set_text_color(0, 0, 0)
        pdf.ln(3)

        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(0, 7, "Top Contributing Risk Factors:", ln=True)
        pdf.set_font("Helvetica", "", 10)
        for i, factor in enumerate(risk_result.get("top_risk_factors", []), 1):
            pdf.cell(0, 6, f"   {i}.  {factor}", ln=True)

        # Clinical Summary
        pdf.ln(4)
        self._section_title(pdf, "AI-Generated Clinical Summary")
        pdf.set_font("Helvetica", "", 10)
        pdf.set_fill_color(245, 248, 255)

        # Clean summary - remove any special chars
        clean_summary = clinical_summary.encode(
            'latin-1', 'replace').decode('latin-1')
        pdf.multi_cell(0, 7, clean_summary, fill=True)

        # Disclaimer
        pdf.ln(6)
        pdf.set_font("Helvetica", "I", 8)
        pdf.set_text_color(150, 150, 150)
        pdf.multi_cell(
            0, 5,
            "DISCLAIMER: This report is AI-generated and intended to "
            "assist, not replace, clinical judgment. Always consult "
            "a qualified physician before making medical decisions."
        )

        # Footer
        pdf.set_y(-18)
        pdf.set_font("Helvetica", "", 8)
        pdf.set_text_color(180, 180, 180)
        pdf.cell(0, 6, "MediAgent  |  Confidential Patient Report",
                 align="C")

        # Save
        filename = (
            f"reports/report_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        )
        pdf.output(filename)
        print(f"[{self.name}] Report saved: {filename}")
        return filename

    def _section_title(self, pdf, title):
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(30, 90, 160)
        pdf.cell(0, 8, title, ln=True)
        pdf.set_draw_color(30, 90, 160)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(3)
        pdf.set_text_color(0, 0, 0)

    def _info_table(self, pdf, rows):
        pdf.set_font("Helvetica", "", 10)
        for label, value in rows:
            pdf.set_fill_color(240, 244, 255)
            pdf.cell(70, 7, f"  {label}", fill=True)
            pdf.set_fill_color(255, 255, 255)
            pdf.cell(0,  7, f"  {value}", fill=True, ln=True)


if __name__ == "__main__":
    sample_patient = {
        'gender': 1, 'age': 75,
        'time_in_hospital': 8, 'num_medications': 18,
        'number_inpatient': 3, 'number_emergency': 1,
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
    sample_summary = (
        "The patient, a 75-year-old male, is classified as LOW RISK "
        "with a predicted readmission score of 21.6%. Key contributing "
        "factors include prior inpatient visits and extended hospital stay. "
        "It is recommended that the physician arrange close outpatient "
        "follow-up and review medication management before discharge."
    )

    agent = ReportAgent()
    filepath = agent.generate_report(
        sample_patient, sample_risk, sample_summary
    )
    print(f"\nReport generated: {filepath}")