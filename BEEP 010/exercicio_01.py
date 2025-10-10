LIMITE_NUMERO = 10
lista_inteiros = []

try:
    while True:
        try:
            numero = int(input("Digite números aqui: "))
            
            lista_inteiros.append(numero)

            if len(lista_inteiros) >= LIMITE_NUMERO:
                raise RuntimeError("Tamanho do vetor previsto foi excedido.")
            
            if numero == 0:
                break
                
        except ValueError:
            raise ValueError("Tipo inválido.")
    
    print("Lista completa:", *lista_inteiros)

except RuntimeError as e:
    print(f"Erro: {e}")
except ValueError as e:
    print(f"Erro: {e}")