

def saudar(nome, saudacao):
    if saudacao == "":
        saudacao = "Olá"

    return f"\n{saudacao}, {nome}"


print((saudar(input("Nome: "), input("Saudação: "))))
