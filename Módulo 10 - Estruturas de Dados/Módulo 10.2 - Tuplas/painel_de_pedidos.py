# PAINEL DE PEDIDOS
pedidos = [
    ("PED-101", "PE", 189.90, "pago"),
    ("PED-102", "SP", 54.00, "cancelado"),
    ("PED-103", "PE", 320.50, "pago"),
    ("PED-104", "RJ", 1250.00, "pago"),
    ("PED-105", "PE", 89.90, "pendente"),
    ("PED-106", "SP", 45.00, "Pago")
]

STATUS_VALIDOS = ("pago", "pendente", "cancelado")

status_do_dia = []
faturamento = 0
maior = ("", 0)

# 1. Percorrer os pedidos e separar as informações de cada tupla.
for codigo, estado, valor, status in pedidos:
    # 2. Verificar se o status do pedido é válido.
    if status not in STATUS_VALIDOS:
        print(f"Status desconhecido em {codigo}: {status}")
        continue
    
    # 3. Armazenar os status válidos.
    status_do_dia.append(status)
    
    # 4. Considerar apenas os pedidos pagos no faturamento.
    if status != "pago":
        continue
    
    faturamento += valor
    # faturamento = faturamento + valor
    
    # 5. Identificar o pedido de maior valor.
    if valor > maior[1]:
        maior = (codigo, valor)
 
# 6. Recuperar o código e o valor do maior pedido.       
codigo_maior, valor_maior = maior

# 7. Exibir a quantidade de pedidos por status.
print(f"\nPagos: {status_do_dia.count('pago')}")
print(f"Pendentes: {status_do_dia.count('pendente')}")
print(f"Cancelados: {status_do_dia.count('cancelado')}")

# 8. Exibir o faturamento total.
print(f"Faturamento: R$ {faturamento:.2f}")

# 9. Exibir o pedido de maior valor.
print(f"Maior: {codigo_maior} (R$ {valor_maior:.2f})")