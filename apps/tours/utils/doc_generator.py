from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH


def create_docx_report(officer, report_text):

    document = Document()

    # Title
    title = document.add_heading("TOUR REPORT", level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Officer details
    document.add_paragraph(f"Name: {officer.name}")
    document.add_paragraph(f"Designation: {officer.designation}")

    document.add_paragraph("")

    # Report content
    document.add_paragraph(report_text)

    filename = "tour_report.docx"

    document.save(filename)

    return filename