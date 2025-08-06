from fpdf import FPDF

def generate_tax_pdf(full_name, year, declared_income, tax_amount):
    pdf = FPDF()
    pdf.add_page()

    # Подключаем шрифт DejaVu с поддержкой Unicode (файл должен лежать рядом)
    pdf.add_font('DejaVu', '', 'DejaVuSans.ttf', uni=True)
    pdf.set_font('DejaVu', '', 14)

    pdf.cell(200, 10, txt="📄 Crypto Tax Report", ln=True, align='C')
    pdf.ln(10)
    pdf.cell(200, 10, txt=f"👤 Name: {full_name}", ln=True)
    pdf.cell(200, 10, txt=f"📅 Year: {year}", ln=True)
    pdf.cell(200, 10, txt=f"💰 Declared Income: {declared_income}", ln=True)
    pdf.cell(200, 10, txt=f"💸 Tax Amount: {tax_amount}", ln=True)

    filename = f"tax_report_{year}.pdf"
    pdf.output(filename)
    return filename
