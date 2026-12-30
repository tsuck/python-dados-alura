# 3) Faça um código que colete em uma lista 5 números inteiros quaisquer e imprima a lista. Exemplo: [1,4,7,2,4].

lista_numeros = []

for i in range(1, 6):
    numero = int(input(f'Digite o {i}º número inteiro: '))
    lista_numeros.append(numero)

print(f'Lista de números inseridos: {lista_numeros}')
