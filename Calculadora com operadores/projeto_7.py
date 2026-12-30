# Crie um programa que solicite dois valores numéricos, um numerador e um denominador e realize a divisão inteira entre os dois valores. Deixe claro que o valor do denominador não pode ser 0.

numerador = int(input('Digite o numerador: '))
print('O denominador não pode ser 0.')
denominador = int(input('Digite o denominador: '))
divisao_inteira = numerador // denominador
print(divisao_inteira)
