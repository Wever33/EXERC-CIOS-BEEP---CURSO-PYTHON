

def calcular_imc(peso, altura):
    return peso/(altura**2)


def situacao(result):

    if result < 18.5:
        return "Abaixo do peso normal"

    elif result >= 18.5 and result <= 24.9:
        return "Peso normal" 
    
    elif result >= 25 and result <= 29.9:
        return "Excesso de peso" 
    
    elif result > 30.0 and result <= 34.9:
        return "Obesidade classe I"

    elif result > 35.0 and result <= 39.9:
        return "Obesidade classe II" 
    
    else:
        return "Obesidade classe III" 
    
result = calcular_imc(float(input("Peso (kg): ")), float(input("Altura (m): ")))

print(situacao(result))
