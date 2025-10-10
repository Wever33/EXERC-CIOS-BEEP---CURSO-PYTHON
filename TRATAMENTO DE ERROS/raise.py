def validaValor(numero):
    if (numero<0 or numero>10):

        raise ValueError

try:
    validaValor(11)
except ValueError:
    print('Numero fora da faixa permitida')
else:
    print("Sem erro/excecção")
finally: # Executa o bloco independente 
    print("Código erro independente de erro/exceção")

# Para encerrar o programa usamos o raise   