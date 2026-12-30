# 3) Escreva um programa que determine se uma letra fornecida pela pessoa usuária é uma vogal ou consoante.

letra = input('Digite uma letra: ').strip().lower()
vogais = 'aeiou'

if letra in vogais:
    print('A letra é uma vogal.')
else:
    print('A letra é uma consoante.')
