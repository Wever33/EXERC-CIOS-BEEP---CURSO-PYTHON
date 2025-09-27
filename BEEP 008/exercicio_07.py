

def processar_pedido(nome, *pedido, **detalhes):
    
    print(f""" 
        Nome: {nome}
        Pedidos: {" | ".join(pedido)}

        Detalhes adicionais:
        Pagamento: {detalhes["pagamento"]}
        Entrega: {detalhes["entrega"]}
          """)
    
processar_pedido("Weverton", "Arroz", "Feijão", pagamento = "cartão", entrega = "Urgente")