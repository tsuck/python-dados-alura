# 15) O setor de RH pediu ajuda para analisar as idades de colaboradores(as) de 4 setores. Calcule a média de idade de cada setor, a idade média geral entre todos os setores e quantas pessoas estão acima da idade média geral.

dados = {
    'Setor A': [22, 26, 30, 30, 35, 38, 40, 56, 57, 65],
    'Setor B': [22, 24, 26, 33, 41, 49, 50, 54, 60, 64],
    'Setor C': [23, 26, 26, 29, 34, 35, 36, 41, 52, 56],
    'Setor D': [19, 20, 25, 27, 34, 39, 42, 44, 50, 65],
}

total_idades = 0
total_pessoas = 0

for setor, idades in dados.items():
    media_setor = sum(idades) / len(idades)
    print(f'O {setor} tem a média de {media_setor:.2f} anos.')
    total_idades += sum(idades)
    total_pessoas += len(idades)

media_geral = total_idades / total_pessoas
print(f'A média geral de idade é {media_geral:.2f} anos.')

acima_media = 0
for idades in dados.values():
    for idade in idades:
        if idade > media_geral:
            acima_media += 1

print(f'{acima_media} pessoas estão acima da idade média geral.')
