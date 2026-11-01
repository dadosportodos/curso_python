pagamento_aprovado = False
tem_estoque = False

if pagamento_aprovado:
    if tem_estoque:
        print("Separar pedido para enviado")
    else:
        print("Sem estoque: avisar ao cliente")
else:
    print("Aguardando confirmação do pagamento")
    
if pagamento_aprovado and tem_estoque:
    print("Separar pedido para enviado")
else:
    print("Aguardando confirmação do pagamento")