import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

#Generates a PDF with the 5 metrics and a comparison of rows flagged with errors
def generateReport(metrics: dict, processed: pd.DataFrame, original: pd.DataFrame, fileName: str = 'Final Report.pdf'):    
    output_path = f"/tmp/{fileName}"
    doc = SimpleDocTemplate(output_path, pagesize=landscape(letter))
    styles = getSampleStyleSheet()
    elements = []

    tableStyle = TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
    ])

    #Page 1: Metrics summary
    elements.append(Paragraph("Month's Report", styles['Title']))
    elements.append(Spacer(1, 12))

    summaryLines = [
        "Final findings of this month's report.",
        f"Total number of input records: {metrics['Total number of input records']}",
        f"Average production time: {metrics['Average production time']}",
        f"Total defects: {metrics['Total defects']}",
        f"Percentage of records with error: {metrics['Percentage of records with error']}%",
        "Production count by machine:",
    ]

    for line in summaryLines:
        elements.append(Paragraph(line))
        elements.append(Spacer(1, 6))

    machineCounts = metrics.get('Production count by machine', {})
    if machineCounts:
        for machine, count in machineCounts.items():
            elements.append(Paragraph(f"&nbsp;&nbsp;&nbsp;&nbsp;{machine}: {count}"))
    else:
        elements.append(Paragraph("No active production records."))

    #Page 2: Records with errors (Original vs Processed)
    elements.append(PageBreak())
    elements.append(Paragraph("Records With Errors", styles['Title']))
    elements.append(Spacer(1, 12))

    errorsDf = processed.loc[processed['Has Errors'] == True]

    if errorsDf.empty:
        elements.append(Paragraph("No records with errors."))
    else:
        originalErrors = original.loc[errorsDf.index]

        for label, targetDf in [("Original Rows", originalErrors), ("Processed Rows", errorsDf)]:
            elements.append(Paragraph(label, styles['Heading2']))
            elements.append(Spacer(1, 6))

            cleanDf = targetDf.astype(object).where(targetDf.notna(), '')
            cleanDf.insert(0, 'CSV Row', targetDf.index + 2)  # use targetDf.index for 0-based
            tableData = [list(cleanDf.columns)] + cleanDf.astype(str).values.tolist()

            table = Table(tableData, repeatRows=1)
            table.setStyle(tableStyle)
            elements.append(table)
            elements.append(Spacer(1, 18))

    doc.build(elements)
    return output_path