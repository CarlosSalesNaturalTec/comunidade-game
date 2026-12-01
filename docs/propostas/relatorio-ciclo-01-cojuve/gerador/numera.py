import io, sys
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import subprocess
capa, miolo, out = sys.argv[1:4]
w = PdfWriter(); w.append(capa); w.append(miolo)
total = len(w.pages)
for i, pg in enumerate(w.pages[1:], start=2):
    buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=A4)
    c.setFont("Helvetica", 7.5); c.setFillColorRGB(0x5c/255, 0x68/255, 0x85/255)
    c.drawRightString(A4[0] - 18 / 25.4 * 72, 7.3 / 25.4 * 72, f"página {i} de {total}")
    c.save(); buf.seek(0)
    pg.merge_page(PdfReader(buf).pages[0])
w.add_metadata({"/Title": "Comunidade Game — Relatório do Ciclo 1 e proposta de apoio", "/Author": "Comunidade Game"})
w.write(out); print(total)
