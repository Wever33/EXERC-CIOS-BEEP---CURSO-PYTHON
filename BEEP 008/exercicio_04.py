

def analisar_notas(*notas):
    
    maior_nota = max(notas)
    menor_nota = min(notas)
    media = sum(notas) / len(notas)

    return f"Maior nota: {maior_nota}\nMenor nota: {menor_nota}\nMédia das notas: {media}"

print(analisar_notas(1, 2, 3, 4))


