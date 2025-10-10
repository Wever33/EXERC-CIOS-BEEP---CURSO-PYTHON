def dividir(a,b):
    return a/b

try:
    n1=int(input('Digite um numero inteiro: '))
    n2=int(input('Digite um numero inteiro: '))
    try:
        print('Resultado: ', dividir(n1,n2))
    except ZeroDivisionError as zde:
        print(f'Divisão por zero não pode ser executada. Em inglês --> {zde} ')
except ValueError as e:
    print(f'Tipo do número não é inteiro. Em inglês --> {e}')
except BaseException as g: # Coringa ou BaseException / Exception
    print(f" Erro ---> {g}")