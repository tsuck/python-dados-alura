# 9) Em uma eleição para gerência em uma empresa com 20 pessoas colaboradoras, existem quatro candidatos(as). Escreva um programa que calcule o(a) vencedor(a) da eleição.

votos_candidato1 = 0
votos_candidato2 = 0
votos_candidato3 = 0
votos_candidato4 = 0
votos_nulos = 0
votos_brancos = 0

for i in range(1, 21):
    voto = int(input(f'Colaborador(a) {i} - Informe seu voto (1-4 candidatos, 5 nulo, 6 branco): '))

    while voto not in (1, 2, 3, 4, 5, 6):
        voto = int(input(f'Voto inválido! Colaborador(a) {i} - Informe um valor de 1 a 6: '))

    if voto == 1:
        votos_candidato1 += 1
    elif voto == 2:
        votos_candidato2 += 1
    elif voto == 3:
        votos_candidato3 += 1
    elif voto == 4:
        votos_candidato4 += 1
    elif voto == 5:
        votos_nulos += 1
    elif voto == 6:
        votos_brancos += 1

total_votos = 20

print(f'\nVotos candidato 1: {votos_candidato1}')
print(f'Votos candidato 2: {votos_candidato2}')
print(f'Votos candidato 3: {votos_candidato3}')
print(f'Votos candidato 4: {votos_candidato4}')
print(f'Votos nulos: {votos_nulos}')
print(f'Votos em branco: {votos_brancos}')
print(f'Percentual de votos nulos: {(votos_nulos / total_votos * 100):.2f}%')
print(f'Percentual de votos em branco: {(votos_brancos / total_votos * 100):.2f}%')

maior_votos = max(votos_candidato1, votos_candidato2, votos_candidato3, votos_candidato4)
vencedores = []

if votos_candidato1 == maior_votos:
    vencedores.append('Candidato 1')
if votos_candidato2 == maior_votos:
    vencedores.append('Candidato 2')
if votos_candidato3 == maior_votos:
    vencedores.append('Candidato 3')
if votos_candidato4 == maior_votos:
    vencedores.append('Candidato 4')

if maior_votos == 0:
    print('Nenhum candidato recebeu votos.')
elif len(vencedores) == 1:
    print(f'Vencedor(a) da eleição: {vencedores[0]} com {maior_votos} votos.')
else:
    print(f'Houve empate entre: {", ".join(vencedores)} com {maior_votos} votos cada.')
