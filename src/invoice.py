from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_invoice_pdf(invoice, file_name = "invoice.pdf"):
    pdf = canvas.Canvas(filename, pagesize = letter)
    width, height = letter

    y = height - 50

    # Set front and size for the text and also create the title of the invoice
    pdf.setFront("Helvetica-Bold", 16)
    pdf.drawString(50, y, "GM Construction Customer Invoice")

    # Space down and draw invoice number
    y -= 40
    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, y, f"Invoice #: {invoice['invoice_number']}")

    # Space down and draw customer name
    y -= 20
    pdf.drawString(50, y, f"Customer Name: {invoice['customer_name']}")

    # Space down and draw the job name
    y -= 20 
    pdf.drawString(50, y, f"Job Name: {invoice['job_name']}")

    # Space down and draw materials header
    y -= 40
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Materials")

    # Space down and draw the materials header
    y -= 25
    pdf.setFont("Helvetica-Bold", 12)
    # loop through the materials and draw each one
    for material in invoice['materials']:
        pdf.drawString(
            50, 
            y,
            f"{item_description} - Qty"
        )

