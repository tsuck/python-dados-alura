# 14) Uma equipe de cientistas de dados está estudando a diversidade biológica em uma floresta. Escreva um código para calcular a média de espécies por área e identificar a área com a maior diversidade biológica.

dados = {
    'Área Norte': [2819, 7236],
    'Área Leste': [1440, 9492],
    'Área Sul': [5969, 7496],
    'Área Oeste': [14446, 49688],
    'Área Centro': [22558, 45148],
}

maior_diversidade = ''
maior_soma = 0

for area, especies in dados.items():
    soma_especies = sum(especies)
    media = soma_especies / len(especies)
    print(f'A {area} tem a média de {media:.2f} espécies.')

    if soma_especies > maior_soma:
        maior_soma = soma_especies
        maior_diversidade = area

print(f'A área com a maior diversidade biológica é a {maior_diversidade} ({maior_soma} espécies).')
