from datetime import datetime
import os

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(score, level, keywords, links, flags, summary):
    filename = "reports/phishing_report.pdf"

    filename = os.path.join(
    "reports",
    f"phishing_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
)
    styles = getSampleStyleSheet()
    pdf = SimpleDocTemplate(filename)

    story = []

    story.append(Paragraph("<b>Phishing Analysis Report</b>", styles["Title"]))

    story.append(Paragraph(f"<b>Risk Score:</b> {score}/100", styles["Normal"]))
    story.append(Paragraph(f"<b>Risk Level:</b> {level}", styles["Normal"]))

    story.append(Paragraph("<br/><b>Keywords</b>", styles["Heading2"]))
    story.append(Paragraph(", ".join(keywords) if keywords else "None", styles["Normal"]))

    story.append(Paragraph("<br/><b>Links</b>", styles["Heading2"]))
    story.append(Paragraph("<br/>".join(links) if links else "None", styles["Normal"]))

    story.append(Paragraph("<br/><b>Red Flags</b>", styles["Heading2"]))
    story.append(Paragraph("<br/>".join(flags) if flags else "None", styles["Normal"]))

    story.append(Paragraph("<br/><b>Summary</b>", styles["Heading2"]))
    story.append(Paragraph(summary, styles["Normal"]))

    pdf.build(story)

    return filename