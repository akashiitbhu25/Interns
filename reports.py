from fpdf import FPDF
import pandas as pd

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Intern Progress Report', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_pdf(intern_data):
    pdf = PDFReport()
    pdf.add_page()
    
    # Font settings
    pdf.set_font("Arial", size=12)
    
    # Details
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(40, 10, "Name:", 0, 0)
    pdf.set_font("Arial", '', 12)
    pdf.cell(0, 10, str(intern_data.get('Activity', 'N/A')), 0, 1)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(40, 10, "Institute:", 0, 0)
    pdf.set_font("Arial", '', 12)
    pdf.cell(0, 10, str(intern_data.get('Institute', 'N/A')), 0, 1)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(40, 10, "Course:", 0, 0)
    pdf.set_font("Arial", '', 12)
    pdf.cell(0, 10, str(intern_data.get('Course', 'N/A')), 0, 1)

    pdf.ln(5)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(40, 10, "Duration:", 0, 0)
    pdf.set_font("Arial", '', 12)
    start = pd.to_datetime(intern_data.get('Start')).strftime('%Y-%m-%d') if pd.notnull(intern_data.get('Start')) else 'N/A'
    end = pd.to_datetime(intern_data.get('End')).strftime('%Y-%m-%d') if pd.notnull(intern_data.get('End')) else 'N/A'
    pdf.cell(0, 10, f"{start} to {end}", 0, 1)
    
    pdf.ln(10)
    
    # Objectives
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Major Objective / Project:", 0, 1)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 10, str(intern_data.get('Objective', 'No objective defined.')))
    
    pdf.ln(10)
    
    # Progress/Status (Placeholder for now as it's not strictly in the excel)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Current Status / Notes:", 0, 1)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 10, str(intern_data.get('Notes', '')))
    
    return pdf.output(dest='S').encode('latin-1')
