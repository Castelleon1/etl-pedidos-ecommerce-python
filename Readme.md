# Pipeline ETL de Pedidos de E-commerce (Python)

Mini-projeto em Python puro desenvolvido para simular um **pipeline de dados ETL** (*Extract, Transform, Load*) focado no processamento, limpeza e agregação de pedidos brutos de e-commerce.

Este projeto faz parte da minha trilha de estudos em **Engenharia de Dados**, evoluindo de uma abordagem **funcional** (v1) para **Programação Orientada a Objetos (POO) com *List Comprehensions*** (v2), aplicando conceitos fundamentais de qualidade de dados, modularização e imutabilidade antes de avançar para frameworks de dados em larga escala (como Pandas e PySpark).

---

## O Problema

Dados vindos de sistemas externos frequentemente chegam "sujos" — com valores numéricos formatados como texto, registros corrompidos ou pedidos que não devem entrar no faturamento. O objetivo deste pipeline é ingerir esses dados brutos de forma resiliente, filtrar apenas vendas efetivadas, aplicar regras de negócio e gerar métricas consolidadas.

---

## Estrutura do Repositório

```text
etl-pedidos-ecommerce-python/
├── pipeline_etl.py       # v1: Abordagem funcional (dicionários + map/filter/reduce)
├── pipeline_etl_poo.py   # v2: POO (classe Pedido) + List Comprehensions + Quarentena
└── README.md
```

---

## Arquitetura do Pipeline

### v1 — Abordagem Funcional (`pipeline_etl.py`)

O fluxo é dividido em funções modulares com responsabilidade única:

1. **Extração (`pedidos_brutos`):** Lista de dicionários simulando registros brutos de entrada (com valores em `str`, status variados e um registro propositalmente corrompido).
2. **Limpeza e Tipagem (`limpar_pedidos`):** Converte o campo `"valor"` de `str` para `float` com tratamento de exceções (`try / except ValueError / else`), isolando e registrando pedidos inválidos sem interromper a execução do pipeline.
3. **Filtro (`filtrar_pagos`):** Utiliza `filter` + `lambda` para manter apenas os pedidos com `"status": "pago"`.
4. **Transformação / Enriquecimento (`aplicar_desconto_vip`):** Utiliza `map` + `lambda` com desempacotamento de dicionário (`{**x, ...}`) para aplicar um desconto padrão de 10% mantendo a **imutabilidade** dos dados originais.
5. **Agregação Total (`calcular_faturamento`):** Utiliza `reduce` + `lambda` para consolidar o faturamento geral.
6. **Agregação por Categoria (`agrupar_faturamento_por_categoria`):** Equivalente a um `GROUP BY categoria` com `SUM(valor)` em SQL, utilizando dicionários e arredondamento com `round(..., 2)` para evitar imprecisão de ponto flutuante.

### v2 — POO + *List Comprehensions* (`pipeline_etl_poo.py`)

Evolução da arquitetura modelando cada registro como um objeto com regras próprias:

1. **Modelagem e *Fail Fast* (`Pedido`):** O construtor (`__init__`) converte `valor` para `float` e deixa o `ValueError` subir quando o dado é inválido, impedindo a criação de objetos corrompidos ou mascarados com `0.0` / `None`.
2. **Ingestão e Quarentena (*Dead Letter Queue*):** Percorre `dados_brutos` instanciando `Pedido(**item)` dentro de `try / except ValueError / else`, separando os objetos válidos (`validos`) dos registros brutos com problema (`invalidos`) para preservar a rastreabilidade do erro.
3. **Filtro com objetos vivos (`pagos`):** Usa *List Comprehension* chamando o método `esta_pago()`, mantendo as instâncias de `Pedido` intactas durante o fluxo de processamento.
4. **Cálculo puro e idempotente (`calcular_valor_com_desconto`):** Retorna o valor com desconto padrão de 10% arredondado com `round(..., 2)` sem sobrescrever `self.valor` — evitando desconto duplo se o método for chamado mais de uma vez.
5. **Saídas com *List Comprehensions* (`valor_com_desconto` e `resumo_cliente`):** Gera a lista de valores com desconto e a formatação final dos clientes apenas na etapa de exibição.

---

## Comparativo entre as Versões

| Critério | `pipeline_etl.py` (v1) | `pipeline_etl_poo.py` (v2) |
| :--- | :--- | :--- |
| **Paradigma** | Funcional | Orientado a Objetos + *List Comprehensions* |
| **Estrutura dos registros** | Dicionários soltos | Instâncias da classe `Pedido` |
| **Filtro e transformação** | `filter`, `map` e `reduce` | *List Comprehensions* sobre objetos vivos |
| **Dados inválidos** | Log e descarte com `try/except` | *Fail Fast* no construtor + quarentena (`invalidos`) |
| **Cálculo de desconto** | Função isolada com `{**x, ...}` | Método `calcular_valor_com_desconto()` idempotente |

---

## Como Executar

### Pré-requisitos
- Python 3.8+ (não requer bibliotecas externas; a v1 utiliza apenas `functools` da biblioteca padrão).

### Passo a passo
```bash
# Clone o repositório
git clone [https://github.com/Castelleon1/etl-pedidos-ecommerce-python.git](https://github.com/Castelleon1/etl-pedidos-ecommerce-python.git)

# Acesse a pasta do projeto
cd etl-pedidos-ecommerce-python

# Execute a v1 (funcional)
python pipeline_etl.py

# Execute a v2 (POO + List Comprehensions)
python pipeline_etl_poo.py
```

---

## Exemplo de Saída

Dado o conjunto de entrada com 6 pedidos (1 inválido, 1 cancelado, 1 pendente e 3 pagos):

### `pipeline_etl.py` (v1)
```text
O pedido 103 está invalido
Faturamento total: 612.45
Faturamento por categoria: {'Eletrônicos': 225.0, 'Games': 387.45}
```

### `pipeline_etl_poo.py` (v2)
```text
Valores com desconto: [225.0, 108.45, 279.0]
Resumo de clientes: ['Ana - R$ 225.00', 'Diego - R$ 108.45', 'Fábio - R$ 279.00']
Quarentena (inválidos): [{'id': 103, 'cliente': 'Carla', 'valor': 'erro', 'status': 'pago', 'categoria': 'Eletrônicos'}]
```

---

## Conceitos Praticados

- Tratamento de exceções (`try / except / else`) e padrão *Fail Fast*
- Quarentena de registros inválidos (*Dead Letter Queue*)
- Programação funcional (`lambda`, `map`, `filter`, `reduce`)
- Programação Orientada a Objetos (classes, construtor, métodos de instância e desempacotamento `**kwargs`)
- *List Comprehensions* e formatação com *f-strings* (`:.2f`)
- Imutabilidade de estruturas de dados e idempotência de transformações
- Lógica de agregação (`GROUP BY` e `SUM` com dicionários)
- Precisão numérica com `round()`
- Modularização e código limpo

---

## Próximos Passos (Evolução do Projeto)

- [x] Refatorar `map` e `filter` utilizando *List Comprehensions* (`pipeline_etl_poo.py`).
- [x] Modelar os registros com POO e isolar dados corrompidos em quarentena (DLQ).
- [ ] Adicionar subclasse `PedidoVIP` (herança com `super()`) e encapsular o pipeline em `ProcessadorPedidos`.
- [ ] Implementar `__str__` / `__repr__` e encapsulamento com `@property`.
- [ ] Ler os dados brutos de um arquivo `.csv` ou `.json` real.
- [ ] Exportar o relatório consolidado em um novo arquivo de saída.
- [ ] Adicionar logs estruturados com o módulo `logging`.