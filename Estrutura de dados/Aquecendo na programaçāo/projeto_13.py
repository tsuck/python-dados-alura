# 13) As pessoas colaboradoras de um setor vão receber um abono de 10% do salário (mínimo de 200). Transforme os salários em chaves de um dicionário com seus respectivos abonos e informe o total de gastos com o abono, quantos receberam o abono mínimo e o maior valor de abono.

salarios = [1172, 1644, 2617, 5130, 5532, 6341, 6650, 7238, 7685, 7782, 7903]

dic_abonos = {}
total_abono = 0
abonos_minimo = 0
maior_abono = 0

for salario in salarios:
    abono = salario * 0.1
    if abono < 200:
        abono = 200
    dic_abonos[salario] = round(abono, 2)

for abono in dic_abonos.values():
    if abono == 200:
        abonos_minimo += 1
    if abono > maior_abono:
        maior_abono = abono
    total_abono += abono

print(f'Abonos: {dic_abonos}')
print(f'Total de gastos com abonos: R$ {total_abono:.2f}')
print(f'Número de colaboradores que receberam o abono mínimo: {abonos_minimo}')
print(f'Maior valor de abono: R$ {maior_abono:.2f}')
