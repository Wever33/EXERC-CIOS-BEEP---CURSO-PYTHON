import re


MASCARA_NOME = r"^[a-zA-Z ]{5,50}$"
valor_fgts = 0


while True:

    try:

        nome = input("Digite seu nome: ")
        validar_nome = re.match(MASCARA_NOME, nome)

        if not validar_nome:
            raise ValueError("Nome inválido, Digite novamente!")

        if len(nome) < 5 or len(nome) > 50:
            raise RuntimeError("Erro no número de caracteres")

        break
        
    
    except ValueError as e:
        print(f"Erro: {e}")

    except RuntimeError as r:
        print(f"Erro: {r}")

while True:

    try:

        salario = float(input("Digite seu Salário R$: "))

        if salario >= 1100:

            valor_fgts = salario*0.08

            print(f"\nNome: {nome}\nSalário: R$ {salario:.2f}\nFGTS: R$ {valor_fgts:.2f} ")
            break
        
        else:
            raise TypeError("Salário inválido, Digite novamente! Valor minimo (R$ 1100)")
    
    except ValueError:
        print("Erro: Salário deve ser um número válido")
    except TypeError as a:
        print(f"Erro: {a}")








        


