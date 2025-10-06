import re


paragrafo = "Olá! Como você está? Espero que esteja tudo bem. Este é um exemplo de parágrafo. Fim."
MASCARA = r"[.?!]\s*" #identifica o fim de uma frase e ignora os espaços seguintes.
lista = []
setencas = re.split(MASCARA, paragrafo)

for setenca in setencas:
    
    lista_limpa = setenca.strip()
    
    if lista_limpa != "":
        lista.append(lista_limpa)

print(" | ".join(lista))