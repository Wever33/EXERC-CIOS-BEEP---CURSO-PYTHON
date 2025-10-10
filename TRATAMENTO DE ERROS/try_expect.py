

try:
    numero=int(input('Digite um numero inteiro: '))
    print('Número já foi digitado.')
except ValueError:
    print('Tipo do número não é inteiro.')
else:
    print('O numero digitado foi: ', numero)
    