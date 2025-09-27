

lista_email = ['ana@email.com', 'bruno@email.com', 'carla@email.com', 'daniel@email.com', 'ana@email.com', 'bruno@email.com', 'emilia@email.com']
lista_email = set(lista_email)


print(f"Quantidade de emails únicos: {len(lista_email)}\n")


for num, email  in enumerate(lista_email):

    print(f"E-mail {num+1}: {email}")
