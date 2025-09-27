

def gerar_relatorio(**relatorio):

    return f"Nome: {relatorio["nome"]}\nIdade: {relatorio["idade"]} anos\nCidade: {relatorio["cidade"]}\nProfissão: {relatorio["profissao"]}"

print(gerar_relatorio(nome = "João", idade = 30, cidade = "São-Paulo", profissao = "Engenheiro"))