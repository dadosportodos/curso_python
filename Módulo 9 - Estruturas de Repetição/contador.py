# Contador e Acumulador
total = 0
quantidade = 0
maior_venda = 0

for numero_venda in range(1, 6):
    venda = float(input(f"Digite o valor da venda {numero_venda}: R$ "))
    
    total += venda
    # total = total + venda
    quantidade += 1
    # quantidade = quantidade + 1
        
    if venda > maior_venda:
        maior_venda = venda
        
ticket_medio = total / quantidade

print(f"Faturamento: R$ {total:.2f}")
print(f"Quantidade de vendas: {quantidade}")
print(f"Ticket médio: R$ {ticket_medio:.2f}")
print(f"Maior venda: R$ {maior_venda:.2f}")