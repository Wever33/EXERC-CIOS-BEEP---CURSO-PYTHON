import re

tweet = "Adorei a aula de #Python hoje! #Programacao #DataScience com #Regex_poderoso. Sem hashtag aqui."

PADRAO = r"#[a-zA-Z0-9_]+"

hastag = re.findall(PADRAO, tweet)


for result in hastag:
    print(result)