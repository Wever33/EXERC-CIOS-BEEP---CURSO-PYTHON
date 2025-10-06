import re


def validar_placa(placa):

    if re.match(PADRAO_PLACA_NOVO, placa):
        return f"Formato Novo, {True}"
    
    elif re.match(PADRAO_PLACA_ANTIGO, placa):
        return f"Formato Antigo, {True}"

    else:
        return f"Placa: {placa} | incorreta! {False}"
    

PADRAO_PLACA_ANTIGO = r"^[A-Z]{3}[0-9]{4}$"
PADRAO_PLACA_NOVO = r"^[A-Z]{3}[0-9]{1}[A-Z]{1}[0-9]{2}$" # Recomendado usar ^ e $ para garantir a placa inteira
QUANTIDADE_CARROS = 3


for i in range(QUANTIDADE_CARROS):

    placa = input("Digite sua placa: ")
    situacao_placa = validar_placa(placa)
    print(situacao_placa)






