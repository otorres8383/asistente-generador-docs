from flask import Flask, request, send_file, jsonify
from docx import Document
from reportlab.pdfgen import canvas
import io

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"status": "API funcionando correctamente"}), 200

@app.route("/generar-word", methods=["POST"])
def generar_word():
    data = request.json
    texto = data.get("contenido", "Documento sin contenido")
    doc = Document()
    doc.add_heading("Documento generado por IA", 0)
    doc.add_paragraph(texto)
    archivo = io.BytesIO()
    doc.save(archivo)
    archivo.seek(0)
    return send_file(archivo, download_name="documento.docx", as_attachment=True)

@app.route("/generar-pdf", methods=["POST"])
def generar_pdf():
    data = request.json
    texto = data.get("contenido", "Documento sin contenido")
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer)
    c.setFont("Helvetica", 12)
    c.drawString(100, 750, texto)
    c.save()
    buffer.seek(0)
    return send_file(buffer, download_name="documento.pdf", as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
