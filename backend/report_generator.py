import json
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet

def result_json(results: dict) -> str:
    safe = {}
    for k, v in results.items():
        if hasattr(v, "to_dict"):
            safe[k] = v.to_dict(orient="records")
        else:
            safe[k] = v
    return json.dumps(safe, indent=2, default=str)

def save_json(results: dict, path: Path):
    path.write_text(result_json(results), encoding="utf-8")

def dataframe_to_table(df, max_rows=25):
    if df is None or df.empty:
        return [["No data"]]
    cols = list(df.columns)
    data = [cols] + [[str(x)[:80] for x in row] for row in df.head(max_rows).itertuples(index=False, name=None)]
    return data

def save_pdf(results: dict, path: Path):
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(str(path), pagesize=A4, rightMargin=30, leftMargin=30, topMargin=30, bottomMargin=30)
    story = [Paragraph("MediExtract AI — Clinical Information Extraction Report", styles["Title"]),
             Spacer(1, 12),
             Paragraph("Synthetic/de-identified academic analysis only. Not for clinical decision-making.", styles["Normal"]),
             Spacer(1, 12)]
    summary = results.get("summary", {})
    story.append(Paragraph(f"Entities: {summary.get('entities',0)} | Relations: {summary.get('relations',0)} | Events: {summary.get('events',0)} | Dates: {summary.get('dates',0)}", styles["Heading2"]))
    for title, key in [("Entities","entities"),("Relations","relations"),("Events","events"),("Timeline","timeline")]:
        story.append(Spacer(1, 10))
        story.append(Paragraph(title, styles["Heading2"]))
        table = Table(dataframe_to_table(results.get(key)), repeatRows=1)
        table.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.25,colors.grey),("BACKGROUND",(0,0),(-1,0),colors.lightgrey),("FONTSIZE",(0,0),(-1,-1),6)]))
        story.append(table)
    story.append(Spacer(1,10))
    story.append(Paragraph("Methodology: preprocessing → POS tagging → medical entity extraction → normalization → relation extraction → event extraction → time extraction → temporal ordering → graph/analytics.", styles["Normal"]))
    doc.build(story)
