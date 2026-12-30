# 10) Um instituto de meteorologia deseja fazer um estudo de temperatura média de cada mês do ano. Colete e armazene essas temperaturas médias em uma lista, calcule a média anual e mostre todas as temperaturas acima da média anual e em que mês ocorreram por extenso.

meses = [
    'Janeiro', 'Fevereiro', 'Março', 'Abril',
    'Maio', 'Junho', 'Julho', 'Agosto',
    'Setembro', 'Outubro', 'Novembro', 'Dezembro',
]

temperaturas_mensais = []

for mes in meses:
    temperatura = float(input(f'Digite a média de temperatura de {mes}: '))
    temperaturas_mensais.append(temperatura)

media_anual = sum(temperaturas_mensais) / len(temperaturas_mensais)
print(f'\nMédia anual das temperaturas: {media_anual:.2f}°C')
print('Temperaturas acima da média anual:')

for i in range(len(meses)):
    if temperaturas_mensais[i] > media_anual:
        print(f'{meses[i]}: {temperaturas_mensais[i]:.2f}°C')
