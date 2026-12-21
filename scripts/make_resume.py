"""Generate the selected public résumé; authoring only, not a site build step.

Optional dependency: python3 -m pip install reportlab==4.4.3
The source attachment is deliberately not copied into this public repository.
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
INK = colors.HexColor("#263e34")
MUTED = colors.HexColor("#60695f")
ACCENT = colors.HexColor("#a64b2d")
STYLES = {
    "name": ParagraphStyle("name", fontName="Times-Roman", fontSize=27, leading=30, textColor=INK, spaceAfter=7),
    "subtitle": ParagraphStyle("subtitle", fontName="Helvetica", fontSize=10, leading=15, textColor=MUTED, spaceAfter=6),
    "links": ParagraphStyle("links", fontName="Helvetica", fontSize=8.3, leading=12, textColor=INK, spaceAfter=10),
    "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=ACCENT, spaceBefore=12, spaceAfter=7),
    "role": ParagraphStyle("role", fontName="Helvetica-Bold", fontSize=9.7, leading=13, textColor=INK),
    "date": ParagraphStyle("date", fontName="Helvetica", fontSize=8.5, leading=13, textColor=MUTED, alignment=TA_RIGHT),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9, leading=13, textColor=INK, spaceAfter=5),
    "note": ParagraphStyle("note", fontName="Helvetica-Oblique", fontSize=8, leading=12, textColor=MUTED, spaceBefore=12),
}


def p(text, style="body"):
    return Paragraph(text, STYLES[style])


def entry(title, dates, role, description):
    row = Table([[p(title, "role"), p(dates, "date")]], colWidths=[359, 149])
    row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
    return [row, p(role), p(description), Spacer(1, 4)]


def main():
    doc = SimpleDocTemplate(
        str(ROOT / "public/andrew-gaskin-robbins-resume.pdf"),
        pagesize=letter, rightMargin=52, leftMargin=52, topMargin=38, bottomMargin=35,
        title="Andrew Gaskin-Robbins — Public Résumé",
        author="Andrew Gaskin-Robbins",
        subject="Selected professional experience and education",
    )
    story = [
        p("Andrew Gaskin-Robbins", "name"),
        p("Aerospace engineer · Digital engineering · Model-based systems engineering", "subtitle"),
        p('<link href="https://gaskin-robbins.net">gaskin-robbins.net</link> &nbsp; | &nbsp; <link href="https://github.com/Gaskin-Robbins">github.com/Gaskin-Robbins</link><br/><link href="https://www.linkedin.com/in/andrew-gaskins/">linkedin.com/in/andrew-gaskins</link>', "links"),
        p("Aerospace engineer working on behalf of the U.S. Space Force, with experience in systems architecture, requirements, digital engineering, and risk analysis."),
        p("EXPERIENCE", "section"),
    ]
    story += entry("Booz Allen Hamilton", "Jun 2022 – Present", "Associate · Digital Engineering &amp; MBSE", "Model-based systems engineering, architecture modeling, requirements and interface documentation, and engineering-tool integration.")
    story += entry("University of Virginia", "Nov 2021 – May 2022", "Graduate Research Assistant · Risk &amp; Decision Analysis", "Microelectronics supply-chain risk and countermeasures; model-based systems engineering for collaborative, risk-informed decision-making.")
    story += entry("National Geospatial-Intelligence Agency", "Sep 2019 – Aug 2021", "Lead Systems Engineer · Enterprise Requirements", "Enterprise requirements and architecture, stakeholder needs, team leadership, and model-based engineering practices.")
    story += entry("General Atomics Aeronautical Systems", "Jun – Aug 2018", "Program Management Intern · International Programs", "Manufacturing workflow analysis, vendor coordination, and engineering support for production schedules.")
    story += [
        p("EDUCATION", "section"),
        p("<b>University of Virginia</b> · Master of Engineering in Systems Engineering · May 2022"),
        p("<b>The University of Texas at Austin</b> · Bachelor of Science in Aerospace Engineering · May 2019<br/>Minor in Business, McCombs School of Business"),
        p("SELECTED TOOLS &amp; METHODS", "section"),
        p("SysML · UAF · DoDAF · MagicDraw · ModelCenter · DOORS · DNG · Enterprise Architect<br/>Python · MATLAB · JavaScript · SQL · C++ · Git · Jupyter · STK · SolidWorks"),
        p("CERTIFICATIONS", "section"),
        p("INCOSE ASEP · OMG-Certified SysML Professional (OCSMP) II<br/>DAU DAWIA (DoD) Systems Engineering Level II"),
        p("SELECTED PUBLICATIONS", "section"),
        p("SERC AI4SE (2023): <i>Melding Minds and Machines: Harnessing AI Capabilities to Further Model-Based Guided Engineering.</i><br/>IEEE Engineering Management Review (2023): <i>Business Process Modeling for Semiconductor Production Risk Analysis Using IDEF0.</i>"),
        p("Public edition: selected professional experience from the supplied résumé. Contact via LinkedIn.", "note"),
    ]
    doc.build(story)


if __name__ == "__main__":
    main()
