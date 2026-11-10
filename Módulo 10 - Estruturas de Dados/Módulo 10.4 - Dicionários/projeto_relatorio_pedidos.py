# PROJETO: RELATÓRIO DE PEDIDOS

# Simulação de dados recebidos de uma API.
# Há pedidos sem cupom e um pedido sem UF.

pedidos = [
    {"id": "PED-101", "uf": "PE", "valor": 189.90, "status": "pago"},
    {"id": "PED-102", "uf": "SP", "valor": 54.00, "status": "cancelado"},
    {"id": "PED-103", "uf": "PE", "valor": 320.50, "status": "pago", "cupom": "FRETE10"},
    {"id": "PED-104", "uf": "RJ", "valor": 1250.00, "status": "pago"},
    {"id": "PED-105", "valor": 89.90, "status": "pago"},
    {"id": "PED-106", "uf": "SP", "valor": 45.00, "status": "pago"}
]

# Criar um dicionário para armazenar o faturamento por estado.
faturamento = {}

# Criar um dicionário para contar os pedidos por status.
por_status = {}

# Criar um contador para os pedidos pagos que utilizaram cupom.
com_cupom = 0

# Percorrer todos os pedidos utilizando um for.
for pedido in pedidos:
    
    # 1. Obter o status do pedido.
    # Caso a chave "status" não exista, utilizar "desconhecido".
    status = pedido.get("status", "desconhecido")

    # 2. Contar quantos pedidos existem para cada status.
    # Utilizar get() para incrementar a contagem.
    por_status[status] = por_status.get(status, 0) + 1

    # 3. Obter a UF do pedido utilizando get().
    uf = pedido.get("uf")

    # 4. Verificar se o pedido possui UF.
    # Se não possuir:
    # - Exibir uma mensagem informando que o cadastro precisa ser revisado.
    # - Utilizar continue para pular para o próximo pedido.
    if not uf:
        print(f"{pedido['id']} sem estado: revisar cadastro")
        continue

    # 5. Verificar se o status do pedido é diferente de "pago".
    # Se não estiver pago, utilizar continue.
    if status != "pago":
        continue

    # 6. Atualizar o faturamento do estado.
    # Utilizar get() para somar o valor do pedido ao faturamento existente.
    faturamento[uf] = faturamento.get(uf, 0) + pedido["valor"]

    # 7. Verificar se o pedido possui cupom.
    # Se possuir, incrementar o contador de pedidos com cupom.
    if pedido.get("cupom"):
        com_cupom += 1


# 8. Exibir a quantidade de pedidos agrupados por status.
print(f"Por status: {por_status}")

# 9. Percorrer os estados do dicionário de faturamento em ordem alfabética.
# Exibir o faturamento de cada estado com duas casas decimais.
for uf in sorted(faturamento):
    print(f"{uf}: R$ {faturamento[uf]:.2f}")

# 10. Exibir a quantidade de pedidos pagos que utilizaram cupom.
print(f"Pagos com cupom: {com_cupom}")

# SAÍDA ESPERADA
# PED-105 sem estado: revisar cadastro
# Por status: {'pago': 5, 'cancelado': 1}
# PE: R$ 510.40
# RJ: R$ 1250.00
# SP: R$ 45.00
# Pagos com cupom: 1