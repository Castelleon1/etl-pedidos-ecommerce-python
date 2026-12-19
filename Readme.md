# Pipeline ETL de Pedidos de E-commerce (Python)

Mini-projeto em Python puro desenvolvido para simular um **pipeline de dados ETL** (*Extract, Transform, Load*) focado no processamento, limpeza e agregação de pedidos brutos de e-commerce.

Este projeto faz parte da minha trilha de estudos em **Engenharia de Dados**, aplicando conceitos fundamentais de qualidade de dados, programação funcional, modularização e imutabilidade antes de avançar para frameworks de dados em larga escala (como Pandas e PySpark).

---

## O Problema

Dados vindos de sistemas externos frequentemente chegam "sujos" — com valores numéricos formatados como texto, registros corrompidos ou pedidos que não devem entrar no faturamento. O objetivo deste pipeline é ingerir esses dados brutos de forma resiliente, filtrar apenas vendas efetivadas, aplicar regras de negócio e gerar métricas consolidadas.

---

## Arquitetura do Pipeline

O fluxo é dividido em funções modulares com responsabilidade única:

1. **Extração (`pedidos_brutos`):** Lista de dicionários simulando registros brutos de entrada (com valores em `str`, status variados e um registro propositalmente corrompido).
2. **Limpeza e Tipagem (`limpar_pedidos`):** Converte o campo `"valor"` de `str` para `float` com tratamento de exceções (`try / except ValueError / else`), isolando e registrando pedidos inválidos sem interromper a execução do pipeline.
3. **Filtro (`filtrar_pagos`):** Utiliza `filter` + `lambda` para manter apenas os pedidos com `"status": "pago"`.
4. **Transformação / Enriquecimento (`aplicar_desconto_vip`):** Utiliza `map` + `lambda` com desempacotamento de dicionário (`{**x, ...}`) para aplicar um desconto padrão de 10% mantendo a **imutabilidade** dos dados originais.
5. **Agregação Total (`calcular_faturamento`):** Utiliza `reduce` + `lambda` para consolidar o faturamento geral.
6. **Agregação por Categoria (`agrupar_faturamento_por_categoria`):** Equivalente a um `GROUP BY categoria` com `SUM(valor)` em SQL, utilizando dicionários e arredondamento com `round(..., 2)` para evitar imprecisão de ponto flutuante.

---

## Como Executar

### Pré-requisitos
* Python 3.8+ (não requer bibliotecas externas; utiliza apenas `functools` da biblioteca padrão).

### Passo a passo
```bash
# Clone o repositório
git clone [https://github.com/Castelleon1/etl-pedidos-ecommerce-python.git](https://github.com/Castelleon1/etl-pedidos-ecommerce-python.git)

# Acesse a pasta do projeto
cd etl-pedidos-ecommerce-python

# Execute o pipeline
python pipeline_etl.py

```

---

## Exemplo de Saída

Dado o conjunto de entrada com 6 pedidos (1 inválido, 1 cancelado, 1 pendente e 3 pagos):

```text
O pedido 103 está invalido
Faturamento total: 612.45
Faturamento por categoria: {'Eletrônicos': 225.0, 'Games': 387.45}
```

---

## Conceitos Praticados

* Tratamento de exceções (`try / except / else`)
* Programação funcional (`lambda`, `map`, `filter`, `reduce`)
* Imutabilidade de estruturas de dados
* Lógica de agregação (`GROUP BY` e `SUM` com dicionários)
* Precisão numérica com `round()`
* Modularização e código limpo

---

## Próximos Passos (Evolução do Projeto)

* [ ] Refatorar `map` e `filter` utilizando *List Comprehensions*.
* [ ] Ler os dados brutos de um arquivo `.csv` ou `.json` real.
* [ ] Exportar o relatório consolidado em um novo arquivo de saída.
* [ ] Adicionar logs estruturados com o módulo `logging`.