from dash import Dash, Input, Output, State, ctx
import dash_bootstrap_components as dbc
from dash.exceptions import PreventUpdate
import dash

from database import init_db, executar, consultar
from logic import consumir_insumos
from ui import layout, gerar_tabela_insumos, gerar_tabela_alertas
import reports

app = Dash(__name__, external_stylesheets=[dbc.themes.CYBORG])
app.title = "Simulador de Produção"
app.layout = layout()
server = app.server

# Inicializa banco
init_db()

# Atualiza dropdown de produtos
@app.callback(
    Output("produto-producao", "options"),
    Input("store-update", "data")
)
def atualizar_dropdown_produtos(_):
    produtos = consultar("SELECT id, nome FROM produtos")
    return [{"label": nome, "value": id_} for id_, nome in produtos]

# Adiciona insumo
@app.callback(
    Output("store-update", "data"),
    Input("btn-add-insumo", "n_clicks"),
    State("insumo-nome", "value"),
    State("insumo-qtd", "value"),
    prevent_initial_call=True
)
def adicionar_insumo(n, nome, qtd):
    if nome and qtd:
        executar("INSERT INTO insumos (nome, quantidade) VALUES (?, ?)", (nome, qtd))
    return {}

# Adiciona produto
@app.callback(
    Output("store-update", "clear_data"),
    Input("btn-add-produto", "n_clicks"),
    State("produto-nome", "value"),
    prevent_initial_call=True
)
def adicionar_produto(n, nome):
    if nome:
        executar("INSERT INTO produtos (nome) VALUES (?)", (nome,))
    return True

# Atualiza tabela e alertas de estoque
@app.callback(
    Output("tabela-insumos", "children"),
    Output("alertas-estoque", "children"),
    Input("store-update", "data")
)
def atualizar_interface(_):
    return gerar_tabela_insumos(), gerar_tabela_alertas()

# ✅ Callback unificado para Produzir, Gerar CSV e Gerar PDF
@app.callback(
    Output("store-update", "modified_timestamp"),
    Output("msg-relatorio", "children"),
    Input("btn-produzir", "n_clicks"),
    Input("btn-gerar-csv", "n_clicks"),
    Input("btn-gerar-pdf", "n_clicks"),
    State("produto-producao", "value"),
    prevent_initial_call=True
)
def acoes_gerais(n_produzir, n_csv, n_pdf, produto_id):
    gatilho = ctx.triggered_id

    try:
        if gatilho == "btn-produzir":
            if not produto_id:
                return dash.no_update, dbc.Alert("Selecione um produto para produzir!", color="warning")

            consumir_insumos(produto_id)
            reports.gerar_pdf_producao(produto_id)
            return n_produzir, dbc.Alert("Produção realizada e relatório gerado!", color="success")

        elif gatilho == "btn-gerar-csv":
            reports.gerar_csv()
            return dash.no_update, dbc.Alert("Relatório CSV gerado com sucesso!", color="info")

        elif gatilho == "btn-gerar-pdf":
            reports.gerar_pdf()
            return dash.no_update, dbc.Alert("Relatório PDF gerado com sucesso!", color="secondary")

    except Exception as e:
        return dash.no_update, dbc.Alert(f"Erro: {str(e)}", color="danger")

# Executa o app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8050, debug=True)
