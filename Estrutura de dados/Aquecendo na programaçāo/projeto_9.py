# 9) Desenvolva um programa que informa a nota de um(a) aluno(a) de acordo com suas respostas. Cada questão vale um ponto e existem as alternativas A, B, C ou D.

respostas = []
gabarito = ['D', 'A', 'C', 'B', 'A', 'D', 'C', 'C', 'A', 'B']
nota = 0

for i in range(len(gabarito)):
    resposta = input(f'Insira a resposta da questão {i + 1} (A, B, C ou D): ').strip().upper()
    respostas.append(resposta)

for i in range(len(gabarito)):
    if respostas[i] == gabarito[i]:
        nota += 1

print(f'Nota final: {nota}')
