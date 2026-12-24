class Pedido:
    
    def __init__(self, id, cliente, valor, status, categoria):
        self.id = id
        self.cliente = cliente
        self.valor = float(valor)
        self.status = status
        self.categoria = categoria
        
    def get_pedido(self):
        return (self.id, self.cliente, self.valor, self.status, self.categoria)

    
    def calcular_valor_com_desconto(self, percentual=0.10):
        return round(self.valor * (1 - percentual), 2)
        

    def esta_pago(self):
        return self.status == "pago"

if __name__ == "__main__":
    dados_brutos = [
        {"id": 101, "cliente": "Ana", "valor": "250.00", "status": "pago", "categoria": "Eletrônicos"},
        {"id": 102, "cliente": "Bruno", "valor": "80.00", "status": "cancelado", "categoria": "Livros"},
        {"id": 103, "cliente": "Carla", "valor": "erro", "status": "pago", "categoria": "Eletrônicos"},
        {"id": 104, "cliente": "Diego", "valor": "120.50", "status": "pago", "categoria": "Games"},
        {"id": 105, "cliente": "Elena", "valor": "45.00", "status": "pendente", "categoria": "Livros"},
        {"id": 106, "cliente": "Fábio", "valor": "310.00", "status": "pago", "categoria": "Games"},
    ]
    
    validos = []
    invalidos = []
    
    for item in dados_brutos:
        try:
            pedido = Pedido(**item)
        except ValueError:
            invalidos.append(item)
        else: 
            validos.append(pedido)
    
    pagos = [v for v in validos if v.esta_pago()]
    
    valor_com_desconto = [p.calcular_valor_com_desconto() for p in pagos]
    
    resumo_cliente = [f"{p.cliente} - R$ {p.calcular_valor_com_desconto():.2f}" for p in pagos]
    
    print(resumo_cliente)