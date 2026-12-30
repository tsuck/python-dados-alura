# 1) Escreva um programa que peça dois números inteiros e imprima todos os números inteiros entre eles.

inicio = int(input('Insira o primeiro número inteiro: '))
fim = int(input('Insira o segundo número inteiro: '))

if inicio < fim:
    for i in range(inicio + 1, fim):
        print(i)
elif inicio > fim:
    for i in range(fim + 1, inicio):
        print(i)
else:
    print('Os números são iguais.')
