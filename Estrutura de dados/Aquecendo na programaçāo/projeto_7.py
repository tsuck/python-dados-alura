# 7) Para um estudo envolvendo o nível de multiplicação de bactérias em uma colônia, foi coletado o número de bactérias por dia (em milhares): [1.2, 2.1, 3.3, 5.0, 7.8, 11.3, 16.6, 25.1, 37.8, 56.9]. Faça um código que gere uma lista contendo o percentual de crescimento de bactérias por dia.

bacterias_colonia = [1.2, 2.1, 3.3, 5.0, 7.8, 11.3, 16.6, 25.1, 37.8, 56.9]
porcentagem_crescimento = []

for i in range(1, len(bacterias_colonia)):
    porcentagem = 100 * (bacterias_colonia[i] - bacterias_colonia[i - 1]) / bacterias_colonia[i - 1]
    porcentagem_crescimento.append(round(porcentagem, 2))

print(f'Porcentagens de crescimento:\n{porcentagem_crescimento}')
