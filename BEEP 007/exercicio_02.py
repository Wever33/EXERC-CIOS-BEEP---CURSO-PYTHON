from collections import Counter



texto = str(input('Digite uma frase: ')).lower().split()
frequencia = Counter(texto) # Esse método conta a quantidade de palavras e transformação em um dicionário, onde a chave é a palavra e o valor é quantidade de vezes que ela aparece 


print("RESULTADO:\n")

for palavra, contagem in frequencia.items():

    if contagem > 1:
        print(f"{palavra} => {contagem} vezes")

    else:
        print(f"{palavra} => {contagem} vez")
    