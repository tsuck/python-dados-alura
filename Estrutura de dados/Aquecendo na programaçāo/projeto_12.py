# 12) Uma pesquisa de mercado foi feita para decidir qual design de marca infantil mais agrada as crianças. Adapte os dados fornecidos para um dicionário e informe o design vencedor e a porcentagem de votos recebidos.

votos = {
    'Design 1': 1334,
    'Design 2': 982,
    'Design 3': 1751,
    'Design 4': 210,
    'Design 5': 1811,
}

total_votos = 0
vencedor = ''
voto_vencedor = 0

for design, quantidade_votos in votos.items():
    total_votos += quantidade_votos
    if quantidade_votos > voto_vencedor:
        voto_vencedor = quantidade_votos
        vencedor = design

porcentagem = 100 * voto_vencedor / total_votos

print(f'{vencedor} é o vencedor com {voto_vencedor} votos.')
print(f'Porcentagem de votos: {porcentagem:.2f}%')
