

try:

    numero = int(input("Informe um número inteiro: "))

    try:
    
        if numero <= 0:
            raise ValueError("Digite números maiores que zero")

        elif numero > 32767:
            raise ValueError("Dado inválido")

        else:

            soma_divisores = 0
            for i in range(1, numero):
                if numero % i == 0:
                    soma_divisores += i
            
            if soma_divisores == numero:

                print(f"{numero} é um número perfeito.")
            else:
                print(f"{numero} não é um número perfeito.")


    except ValueError as a:
        print(f"Erro: {a}")

    except ValueError as e:
        print(f"Erro: {e}")

except ValueError:
    print(f"Erro: Digite números por favor!")
