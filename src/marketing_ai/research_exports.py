"""Export source evidence without executing spreadsheet formulas."""
import io
import json
import textwrap

def export(report, fmt):
    raw=json.dumps(report,ensure_ascii=False,indent=2)
    if fmt=="json": return raw.encode()
    out=io.BytesIO()
    if fmt=="xlsx":
        from openpyxl import Workbook
        wb=Workbook()
        ws=wb.active
        ws.title="Evidence"
        ws.append(["Evidence JSON (one line per row)"])
        for line in raw.splitlines():
            cell=ws.cell(ws.max_row+1,1,line[:32767])
            cell.data_type="s"
        ws.column_dimensions["A"].width=100
        wb.save(out)
    elif fmt=="pdf":
        from reportlab.pdfgen import canvas
        c=canvas.Canvas(out)
        y=800
        for line in raw.splitlines():
            for part in textwrap.wrap(line,95) or [""]:
                if y<45:
                    c.showPage()
                    y=800
                c.setFont("Helvetica",9)
                c.drawString(35,y,part)
                y-=12
        c.save()
    else: raise ValueError("Unsupported export")
    return out.getvalue()
