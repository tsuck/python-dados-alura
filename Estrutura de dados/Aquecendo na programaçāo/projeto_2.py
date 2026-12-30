# 2) Com os mesmos dados da questão anterior, defina quantas compras foram realizadas acima de 3000 reais e calcule a porcentagem quanto ao total de compras.

gastos = [2172.54, 3701.35, 3518.09, 3456.61, 3249.38, 2840.82, 3891.45, 3075.26, 2317.64, 3219.08]

contador_acima_3000 = 0
for gasto in gastos:
    if gasto > 3000:
        contador_acima_3000 += 1

porcentagem_acima_3000 = 100 * contador_acima_3000 / len(gastos)

print(f'{contador_acima_3000} compras foram acima de R$ 3000,00.')
print(f'{porcentagem_acima_3000:.2f}% dos gastos foram acima de R$ 3000,00.')
