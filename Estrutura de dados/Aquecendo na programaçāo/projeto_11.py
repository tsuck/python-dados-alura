# 11) Uma empresa de e-commerce está interessada em analisar as vendas dos seus produtos. Escreva um código que calcule o total de vendas e o produto mais vendido.

dados_vendas = {
    'Produto A': 300,
    'Produto B': 80,
    'Produto C': 60,
    'Produto D': 200,
    'Produto E': 250,
    'Produto F': 30,
}

total_vendas = 0
produto_mais_vendido = ''
unidades_produto_mais_vendido = 0

for produto, vendas in dados_vendas.items():
    total_vendas += vendas
    if vendas > unidades_produto_mais_vendido:
        unidades_produto_mais_vendido = vendas
        produto_mais_vendido = produto

print(f'Total de vendas: {total_vendas}')
print(f'Produto mais vendido: {produto_mais_vendido} ({unidades_produto_mais_vendido} unidades)')
