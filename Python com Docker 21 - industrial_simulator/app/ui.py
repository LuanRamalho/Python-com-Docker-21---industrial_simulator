from dash import html, dcc, Input, Output, State
import dash_bootstrap_components as dbc
import pandas as pd
from database import consultar, executar
from logic import verificar_estoque_baixo, consumir_insumos
import reports

# Formulário de insumos
form_insumos = dbc.Card([
    html.H4("Cadastrar Insumo", className="card-title text-white"),
    dbc.Input(id="insumo-nome", placeholder="Nome do Insumo", type="text"),
    dbc.Input(id="insumo-qtd", placeholder="Quantidade", type="number"),
    dbc.Button("Adicionar", id="btn-add-insumo", color="success", className="mt-2")
], body=True, color="dark")

# Formulário de produtos
form_produtos = dbc.Card([
    html.H4("Cadastrar Produto", className="card-title text-white"),
    dbc.Input(id="produto-nome", placeholder="Nome do Produto", type="text"),
    dbc.Button("Adicionar", id="btn-add-produto", color="primary", className="mt-2")
], body=True, color="dark")

# Botão de produção
botao_producao = dbc.Card([
    html.H4("Iniciar Produção", className="card-title text-white"),
    dcc.Dropdown(id="produto-producao", placeholder="Selecione um produto"),
    dbc.Button("Produzir", id="btn-produzir", color="warning", className="mt-2")
], body=True, color="dark")

def gerar_tabela_insumos():
    insumos = consultar("SELECT id, nome, quantidade FROM insumos")
    return dbc.Table([
        html.Thead(html.Tr([html.Th("ID"), html.Th("Nome"), html.Th("Quantidade")])),
        html.Tbody([
            html.Tr([html.Td(i[0]), html.Td(i[1]), html.Td(i[2])]) for i in insumos
        ])
    ], bordered=True, striped=True, hover=True, responsive=True, className="bg-light")

def gerar_tabela_alertas():
    alertas = verificar_estoque_baixo()
    return [dbc.Alert(f"Insumo '{nome}' com quantidade baixa: {qtd}", color="danger") for nome, qtd in alertas]

def layout():
    return dbc.Container([
        html.H1("Simulador de Produção Industrial", className="text-center text-primary mt-4"),
        html.Hr(),
        dbc.Row([
            dbc.Col(form_insumos, md=4),
            dbc.Col(form_produtos, md=4),
            dbc.Col(botao_producao, md=4),
        ], className="mb-4"),
        # Novo card para relatórios
        dbc.Row([
            dbc.Col(dbc.Card([
                html.H4("Gerar Relatórios", className="card-title text-white"),
                dbc.Button("Gerar CSV", id="btn-gerar-csv", color="info", className="me-2"),
                dbc.Button("Gerar PDF", id="btn-gerar-pdf", color="secondary")
            ], body=True, color="dark"), md=12)
        ], className="mb-4"),
        
        html.H3("Estoque de Insumos", className="text-info"),
        html.Div(id="tabela-insumos"),
        html.Div(id="alertas-estoque", className="mt-3"),
        # Lugar para mostrar mensagens de feedback
        html.Div(id="msg-relatorio", className="mt-3"),
        dcc.Store(id="store-update")
    ], fluid=True)
