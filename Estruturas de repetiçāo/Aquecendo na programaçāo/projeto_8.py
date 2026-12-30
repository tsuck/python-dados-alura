# 8) Vamos entender a distribuição de idades de pensionistas de uma empresa de previdência. Escreva um programa que leia as idades de uma quantidade não informada de clientes e mostre a distribuição em intervalos de [0-25], [26-50], [51-75] e [76-100]. Encerre a entrada de dados com um número negativo.

idade = int(input('Informe a idade (ou um número negativo para encerrar): '))

contador_0_25 = 0
contador_26_50 = 0
contador_51_75 = 0
contador_76_100 = 0

while idade >= 0:
    if 0 <= idade <= 25:
        contador_0_25 += 1
    elif 26 <= idade <= 50:
        contador_26_50 += 1
    elif 51 <= idade <= 75:
        contador_51_75 += 1
    elif 76 <= idade <= 100:
        contador_76_100 += 1

    idade = int(input('Informe a idade (ou um número negativo para encerrar): '))

print('Distribuição de idades:')
print(f'[0-25]: {contador_0_25}')
print(f'[26-50]: {contador_26_50}')
print(f'[51-75]: {contador_51_75}')
print(f'[76-100]: {contador_76_100}')
