status_pedido = input("Status do pedido (pago, enviado, entregue, cancelado, reembolsado): ")

match status_pedido:
    case "pago":
        print("Pagamento confirmado")
    case "enviado":
        print("Pedido a caminho")
    case "entregue":
        print("Pedido entregue")
    case "cancelado" | "reembolsado":
        print("Pedido cancelado ou reembolsado")
    case _:
        print(f"Status desconhecido: {status_pedido}")