# Condições compostas: AND, OR e NOT

idade_cliente = 12
tem_ingresso = True

if idade_cliente >= 18 and tem_ingresso:
    print("Entrada autorizada")
else:
    print("Entrada não autorizada")
    
tem_cupom = False
cliente_premium = True

# if tem_cupom or cliente_premium:
#     print("Cliente com benefício")
# else:
#     print("Cliente não tem benefício")
    

estoque_disponivel = True
if not estoque_disponivel:
    print("Produto indisponível")