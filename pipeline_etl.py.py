from functools import reduce

def limpar_pedidos(lista_pedidos):
    nova_lista = []
    for i in lista_pedidos:
        try:
            i["valor"] = float(i["valor"])
        except ValueError:
            print(f"O pedido {i['id']} está invalido")
        else:
            nova_lista.append(i)
        
    
    return nova_lista

def filtrar_pagos(pedidos_validos):
    
    pagos = list(filter(lambda x: x["status"] == "pago", pedidos_validos))
    
    return pagos

def aplicar_desconto_vip(pedidos_pagos, percentual=0.10):
    # Exemplo usando o for
    # lista_atualizada = []
    # for i in pedidos_pagos:
    #     i["valor"] = round(i["valor"] - (i["valor"] * percentual), 2)
    #     lista_atualizada.append(i)
        
    # return lista_atualizada
    
    # Exemplo com map e lambda
    lista_atualizada = list(map(lambda x: {**x, "valor": round(x["valor"] - (x["valor"] * percentual), 2)}, pedidos_pagos))

    return lista_atualizada

def calcular_faturamento(pedidos_finais):
    faturamento_total = reduce(lambda x, y: x + y["valor"], pedidos_finais, 0)
    
    return faturamento_total

def agrupar_faturamento_por_categoria(pedidos_finais):
    faturamento_categoria = {}
    
    for dicionario in pedidos_finais:
        if dicionario["categoria"] in faturamento_categoria:
            faturamento_categoria[dicionario["categoria"]] = round(faturamento_categoria[dicionario["categoria"]] + dicionario["valor"], 2)
        else:
            faturamento_categoria[dicionario["categoria"]] = dicionario["valor"]
    
    return faturamento_categoria

if __name__ == "__main__":
    pedidos_brutos = [
        {"id": 101, "cliente": "Ana", "valor": "250.00", "status": "pago", "categoria": "Eletrônicos"},
        {"id": 102, "cliente": "Bruno", "valor": "80.00", "status": "cancelado", "categoria": "Livros"},
        {"id": 103, "cliente": "Carla", "valor": "valor_invalido", "status": "pago", "categoria": "Eletrônicos"},
        {"id": 104, "cliente": "Diego", "valor": "120.50", "status": "pago", "categoria": "Games"},
        {"id": 105, "cliente": "Elena", "valor": "45.00", "status": "pendente", "categoria": "Livros"},
        {"id": 106, "cliente": "Fábio", "valor": "310.00", "status": "pago", "categoria": "Games"},
    ]
    
    # Retorna os pedidos limpos com o valores validos e os valores transformados em float / Recebe os valores de pedidos_brutos
    pedidos_lipos = limpar_pedidos(pedidos_brutos)
    
    # Retorna os pedidos com os estatus pagos / Recebe os valroes de pedidos_limpos
    pedidos_pagos = filtrar_pagos(pedidos_lipos)
    
    # Retorna os valores com o desconto de 10% / Recebe os valores de pedidos pagos
    valor_desconto = aplicar_desconto_vip(pedidos_pagos)
    
    # Retorna o faturamento total / Recebe os valores de valor_desconto
    faturamento_final = calcular_faturamento(valor_desconto)
    # print(faturamento_final)
    
    # Retorna o faturamento por categoria / Recebe os valores de valor_desconto
    faturamento_categoria = agrupar_faturamento_por_categoria(valor_desconto)
    print(faturamento_categoria)
    