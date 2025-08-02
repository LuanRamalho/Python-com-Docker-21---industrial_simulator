from database import consultar, executar

def consumir_insumos(produto_id):
    etapas = consultar('SELECT insumo_id, quantidade_usada FROM etapas WHERE produto_id = ?', (produto_id,))
    for insumo_id, quantidade in etapas:
        executar('UPDATE insumos SET quantidade = quantidade - ? WHERE id = ?', (quantidade, insumo_id))

def verificar_estoque_baixo(threshold=10):
    return consultar('SELECT nome, quantidade FROM insumos WHERE quantidade < ?', (threshold,))
