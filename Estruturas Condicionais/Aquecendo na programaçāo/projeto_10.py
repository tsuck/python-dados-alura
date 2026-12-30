# 10) Um programa deve ser escrito para ler dois números e, em seguida, perguntar à pessoa usuária qual operação ele deseja realizar. O resultado da operação deve incluir informações sobre o número - se é par ou ímpar, positivo ou negativo e inteiro ou decimal.

num1 = float(input('Informe o primeiro número: '))
num2 = float(input('Informe o segundo número: '))
operacao = input('Informe a operação desejada (+, -, *, /): ').strip()

operacao_valida = True

if operacao == '+':
    resultado = num1 + num2
elif operacao == '-':
    resultado = num1 - num2
elif operacao == '*':
    resultado = num1 * num2
elif operacao == '/':
    if num2 != 0:
        resultado = num1 / num2
    else:
        print('Erro: não é possível dividir por 0.')
        operacao_valida = False
else:
    print('Operação inválida!')
    operacao_valida = False

if operacao_valida:
    print(f'Resultado da operação: {resultado}')

    if resultado % 1 == 0:
        print('O resultado é inteiro.')
        if resultado % 2 == 0:
            print('O resultado é par.')
        else:
            print('O resultado é ímpar.')
    else:
        print('O resultado é decimal.')
        print('Por ser decimal, não é par nem ímpar.')

    if resultado > 0:
        print('O resultado é positivo.')
    elif resultado < 0:
        print('O resultado é negativo.')
    else:
        print('O resultado é neutro (zero).')
