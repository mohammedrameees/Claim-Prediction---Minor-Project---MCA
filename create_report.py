import os
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_code_block(doc, title, code):
    doc.add_heading(title, level=2)
    p = doc.add_paragraph()
    run = p.add_run(code)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)
    p.paragraph_format.space_after = Pt(12)

def create_full_report():
    doc = Document()
    
    # Title
    title = doc.add_heading('Project Report: AI-Powered Insurance Claim Prediction System', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Proposal Section
    doc.add_heading('1. Executive Proposal', level=1)
    doc.add_paragraph(
        "The Insurance Claim Prediction System is an AI-driven platform tailored for the health insurance market. "
        "It uses a multi-class XGBoost classifier to predict the most appropriate hospital for a patient based on "
        "their insurance category, resident ID, and policy details."
    )
    
    # Workflow
    doc.add_heading('2. System Workflow', level=1)
    doc.add_paragraph("1. Patient logs in and enters details.")
    doc.add_paragraph("2. Validation ensures Resident ID is 7 digits and name is alphabetical.")
    doc.add_paragraph("3. AI Model (XGBoost) predicts the hospital (KIMSHEALTH, Aster, or Badr Al Samaa).")
    doc.add_paragraph("4. The UI displays the recommendation and confidence level.")

    # Source Code Section
    doc.add_heading('3. Full Source Code', level=1)
    
    files = [
        ('app.py', 'Backend Application (Flask)'),
        ('train_model.py', 'Machine Learning Trainer (XGBoost)'),
        ('templates/dashboard.html', 'Frontend Dashboard (HTML/CSS/JS)'),
        ('start.bat', 'Windows Automator Script'),
        ('requirements.txt', 'Project Dependencies')
    ]
    
    for filename, description in files:
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
                add_code_block(doc, description, content)
        else:
            print(f"Warning: {filename} not found.")

    # Save
    output_path = 'Insurance_Claim_Project_Report.docx'
    doc.save(output_path)
    print(f"Report saved to {output_path}")

if __name__ == "__main__":
    create_full_report()
