import streamlit as st
from fpdf import FPDF
from datetime import date

# --- Функция для генерации декларации PDF ---
def generate_tax_pdf(full_name, year, declared_income, tax_amount):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Упрощенная налоговая декларация по криптовалюте", ln=True, align='C')
    pdf.ln(10)
    pdf.cell(200, 10, txt=f"ФИО: {full_name}", ln=True)
    pdf.cell(200, 10, txt=f"Налоговый период: {year}", ln=True)
    pdf.cell(200, 10, txt=f"Задекларированный доход: {declared_income:,} ₽", ln=True)
    pdf.cell(200, 10, txt=f"Сумма налога (13%): {tax_amount:,} ₽", ln=True)
    pdf.ln(10)
    pdf.multi_cell(0, 10, txt="Настоящим подтверждаю, что задекларированная сумма является доходом от продажи цифровой валюты. Декларация составлена добровольно в соответствии с НК РФ.")

    filename = f"declaration_{full_name.replace(' ', '_')}_{year}.pdf"
    pdf.output(filename)
    return filename

# --- Streamlit интерфейс ---
st.set_page_config(page_title="Крипто Налоговый Помощник", page_icon="💰")
st.title("💰 Крипто Налоговый Помощник")
st.markdown("Упрощённая генерация 3-НДФЛ на основе предполагаемого дохода")

with st.form("tax_form"):
    full_name = st.text_input("Введите ФИО")
    year = st.number_input("Год дохода", value=date.today().year - 1, step=1)
    declared_income = st.number_input("Сумма предполагаемого дохода (₽)", value=500000, step=10000)
    submitted = st.form_submit_button("Рассчитать и сгенерировать PDF")

if submitted:
    tax_amount = round(declared_income * 0.13)
    st.success(f"✅ Налог к уплате: {tax_amount:,} ₽")

    pdf_file = generate_tax_pdf(full_name, year, declared_income, tax_amount)
    with open(pdf_file, "rb") as f:
        st.download_button("📄 Скачать PDF декларацию", f, file_name=pdf_file, mime="application/pdf")

    with st.expander("📌 Инструкция по подаче"):
        st.markdown("""
        1. Авторизуйтесь в личном кабинете на [nalog.ru](https://www.nalog.ru).
        2. Выберите подачу 3-НДФЛ за указанный год.
        3. Загрузите PDF, сгенерированный этим помощником.
        4. Укажите способ уплаты налога.
        5. Оплатите до 15 июля следующего года.

        ⚠️ При необходимости — приложите выписку с биржи, скриншоты транзакций или пояснение.
        """)

    st.balloons()
