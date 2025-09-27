

nome, email, profissao, salario, anos_de_experiencia = "", "", "", 0, 0


def criar_perfil(nome, email, **informacoes):

    perfil = {

        "Nome": nome,
        "Email": email,
        "Profissão": informacoes["profissao"],
        "Salário": informacoes["salario"],
        "Anos de experiência": informacoes["experiencia"]

    }

    return perfil


nome = input("Nome: ")
email = input("Email: ")


if nome != "" and email != "":
    profissao = input("Profissão: ")
    salario = float(input("Salário: "))
    anos_de_experiencia = int(input("Anos de expêriencia: "))

    informacoes = {

        "profissao": profissao,
        "salario": salario,
        "experiencia": anos_de_experiencia

        }

    print(criar_perfil(nome=nome, email=email, **informacoes))

else:
    print(f"Os campos (nome e email) são obrigatórios!")
