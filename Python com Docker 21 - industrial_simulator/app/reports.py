import pandas as pd
from fpdf import FPDF
from database import consultar

def gerar_csv():
    insumos = consultar("SELECT nome, quantidade FROM insumos")
    produtos = consultar("SELECT nome FROM produtos")

    df_insumos = pd.DataFrame(insumos, columns=["Nome", "Quantidade"])
    df_produtos = pd.DataFrame(produtos, columns=["Nome"])

    df_insumos.to_csv("relatorio_insumos.csv", index=False)
    df_produtos.to_csv("relatorio_produtos.csv", index=False)

def gerar_pdf():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Relatório de Estoque", ln=True, align="C")

    pdf.set_font("Arial", "", 12)
    insumos = consultar("SELECT nome, quantidade FROM insumos")
    pdf.ln(10)
    pdf.cell(0, 10, "Insumos:", ln=True)

    for nome, qtd in insumos:
        pdf.cell(0, 8, f"Insumo: {nome} - Quantidade: {qtd}", ln=True)

    pdf.output("relatorio_estoque.pdf")

def gerar_pdf_producao(produto_id):
    from datetime import datetime

    # Nome do produto
    produto = consultar("SELECT nome FROM produtos WHERE id = ?", (produto_id,))
    nome_produto = produto[0][0] if produto else "Desconhecido"

    # Estoque atual de insumos
    insumos = consultar("SELECT nome, quantidade FROM insumos")

    # Criação do PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Relatório de Produção", ln=True, align="C")
    pdf.ln(10)

    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 10, f"Produto Produzido: {nome_produto}", ln=True)
    pdf.cell(0, 10, f"Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", ln=True)
    pdf.ln(5)
    pdf.cell(0, 10, "Insumos após produção:", ln=True)
    pdf.ln(3)

    for nome, qtd in insumos:
        pdf.cell(0, 8, f"Insumo: {nome} - Quantidade Atual: {qtd}", ln=True)

    pdf.output("relatorio_producao.pdf")
