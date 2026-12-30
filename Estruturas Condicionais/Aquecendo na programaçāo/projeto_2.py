# 2) Escreva um programa que solicite o percentual de crescimento de produção de uma empresa e informe se houve um crescimento (porcentagem positiva) ou decrescimento (porcentagem negativa).

variacao = float(input('Digite o percentual de crescimento da produção: '))

if variacao > 0:
    print(f'Houve um crescimento de {variacao}%.')
elif variacao < 0:
    print(f'Houve um decrescimento de {variacao}%.')
else:
    print('Não houve crescimento nem decrescimento.')
