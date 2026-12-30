# 12) Um estabelecimento está vendendo combustíveis com descontos variados. Para o etanol, se a quantidade comprada for até 15 litros, o desconto será de 2% por litro. Caso contrário, será de 4% por litro. Para o diesel, se a quantidade comprada for até 15 litros, o desconto será de 3% por litro. Caso contrário, será de 5% por litro. O preço do litro de diesel é R$ 2,00 e o preço do litro de etanol é R$ 1,70. Escreva um programa que leia a quantidade de litros vendidos e o tipo de combustível (E para etanol e D para diesel) e calcule o valor a ser pago pelo cliente.

quantidade_litros = float(input('Informe a quantidade de litros vendidos: '))
tipo_combustivel = input('Informe o tipo de combustível (E para etanol ou D para diesel): ').strip().upper()

if tipo_combustivel == 'E':
    preco_litro = 1.70
    if quantidade_litros <= 15:
        desconto = 0.02
    else:
        desconto = 0.04
elif tipo_combustivel == 'D':
    preco_litro = 2.00
    if quantidade_litros <= 15:
        desconto = 0.03
    else:
        desconto = 0.05
else:
    print('Tipo de combustível inválido!')
    preco_litro = 0
    desconto = 0

if preco_litro > 0:
    valor_desconto = preco_litro * quantidade_litros * desconto
    valor_pago = preco_litro * quantidade_litros - valor_desconto
    print(f'Valor a ser pago pelo cliente: R$ {valor_pago:.2f}')
