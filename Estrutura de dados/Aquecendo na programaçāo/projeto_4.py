# 4) Colete novamente 5 inteiros e imprima a lista em ordem inversa à enviada.

lista_numeros = []

for i in range(1, 6):
    numero = int(input(f'Digite o {i}º número inteiro: '))
    lista_numeros.append(numero)

print(f'Lista de números invertida: {lista_numeros[::-1]}')
