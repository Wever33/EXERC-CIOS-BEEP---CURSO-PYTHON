import re


dados_sujos = " Olá, Mundo! #@$123 Isso é um teste. Com muitos espaços!! "


MASCARA = r"\w+" # \w+ → uma ou mais letras, números ou underscore
dados_limpos = re.findall(MASCARA, dados_sujos, re.UNICODE) # re.UNICODE - Serve para pegar as letras com acentuação


print(*dados_limpos)