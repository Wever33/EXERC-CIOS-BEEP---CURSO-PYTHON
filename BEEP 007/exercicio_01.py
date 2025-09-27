

PRODUTOS = 3
loja = {}


for i in range(3):

    nome_produto = input(f"\n{i+1}°) Digite o nome do produto: ")

    chave = int(input(f"\nDigite o ID de {nome_produto}: "))

    loja[chave] = nome_produto


print("\nÁrea de pesquisa de produto:")
codigo = int(input("\nPesquisar pelo ID: "))


print(f"Produto: {loja[codigo]}")
