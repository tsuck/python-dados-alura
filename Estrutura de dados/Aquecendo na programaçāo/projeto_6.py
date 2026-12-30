# 6) Escreva um programa que peça uma data informando o dia, mês e ano e determine se ela é válida para uma análise.

dia = int(input('Digite o dia: '))
mes = int(input('Digite o mês: '))
ano = int(input('Digite o ano: '))

if ano > 0 and 1 <= mes <= 12:
    if mes == 2:
        if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
            dias_no_mes = 29
        else:
            dias_no_mes = 28
    elif mes in [4, 6, 9, 11]:
        dias_no_mes = 30
    else:
        dias_no_mes = 31

    if 1 <= dia <= dias_no_mes:
        print('Data válida.')
    else:
        print('Data inválida.')
else:
    print('Data inválida.')
