# 13) Em uma empresa de venda de imóveis você precisa criar um código que analise os dados de vendas anuais para ajudar a diretoria na tomada de decisão. O código precisa coletar os dados de quantidade de venda durante os anos de 2022 e 2023 e fazer um cálculo de variação percentual.

venda_2022 = float(input('Informe a quantidade de vendas em 2022: '))
venda_2023 = float(input('Informe a quantidade de vendas em 2023: '))

if venda_2022 == 0:
    print('Não é possível calcular a variação percentual com 0 vendas em 2022.')
else:
    var_percentual = 100 * (venda_2023 - venda_2022) / venda_2022
    print(f'Variação percentual: {var_percentual:.2f}%')

    if var_percentual > 20:
        print('Bonificação para o time de vendas.')
    elif 2 <= var_percentual <= 20:
        print('Pequena bonificação para time de vendas.')
    elif -10 <= var_percentual < 2:
        print('Planejamento de políticas de incentivo às vendas.')
    else:
        print('Corte de gastos.')
