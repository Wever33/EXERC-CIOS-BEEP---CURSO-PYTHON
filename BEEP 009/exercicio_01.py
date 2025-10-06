import re # Importação para o match


artigo = "Entre em contato conosco em suporte@minhaempresa.com.br ou vendas@minhaempresa.org. Você pode me encontrar em meu.email@pessoal.com. Ou, se preferir, use um-email_invalido@.com ou somente texto sem email."

PADRAO_EMAIL = r"[a-zA-Z0-9._+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

match = re.findall(PADRAO_EMAIL, artigo) #Findall - para buscar vários emails. Search() - Para só um eamil


print("Emails retirados do artigo:\n")
for emails in match:
    print(f"{emails}")
