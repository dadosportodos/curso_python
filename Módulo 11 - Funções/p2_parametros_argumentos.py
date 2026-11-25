"""
Objetivos:
- Diferenciar parâmetro de argumento.
- Usar argumentos posicionais.
- Usar argumentos nomeados.
- Definir valores padrão.
"""


# 2.1 — PARÂMETROS E ARGUMENTOS
def enviar_lembrete(nome, valor):
    """
    Exibe um lembrete de cobrança.

    Params:
        nome: parâmetro que recebe o nome do cliente.
        valor: parâmetro que recebe o valor da fatura.
    """
    print(f"Oi, {nome}! Fatura de R$ {valor:.2f} vence amanhã.")

# Luiza e 50 são os argumentos e nome e valor são os parâmetros
enviar_lembrete("Luiza", 50)
enviar_lembrete("Cecília", 100)


# 2.2 — ARGUMENTOS POSICIONAIS
def simular_parcelamento(valor, parcelas):
    """Exibe o valor de cada parcela de uma compra."""
    valor_parcela = valor / parcelas
    print(f"{parcelas}x de R$ {valor_parcela:.2f}")


simular_parcelamento(1200, 12)

# 2.3 — ARGUMENTOS NOMEADOS (KEYWORD ARGUMENTS)
simular_parcelamento(parcelas=1200, valor=12)
# simular_parcelamento(parcelas=1200, 12)
simular_parcelamento(1200, parcelas=12)

# Também podemos misturar argumentos posicionais e nomeados.
# Os posicionais precisam aparecer antes dos nomeados.

# 2.4 — VALORES PADRÃO (DEFAULT PARAMETERS)
def notificar(nome, mensagem, canal="email"):
    """
    Exibe uma notificação para o cliente.

    Se nenhum canal for informado, utiliza e-mail.
    """
    print(f"[{canal}] {nome}: {mensagem}")

# Usa o valor padrão: canal="email".
notificar("Luiza", "Seu pedido saiu para entrega")

# Sobrescreve o valor padrão.
notificar("Brenda", "Seu pedido saiu para entrega", "whatsapp")

notificar(nome="Luiza", mensagem="Seu pedido foi entregue", canal="sms")

# 2.5 — EXEMPLO REUNINDO OS CONCEITOS
def gerar_resumo_compra(cliente, valor, parcelas=1, forma_pagamento="PIX"):
    """
    Exibe um resumo simples de compra
    Params:
        cliente: nome do cliente
        valor: valor da compra
        parcelas: total de parcelas
        forma_pagamento: é a forma de pagamento
    
    """
    valor_parcela = valor / parcelas
    
    print("\nRESUMO DA COMPRA")
    print(f"Cliente: {cliente}")
    print(f"Valor total: R$ {valor:.2f}")
    print(f"Parcelas: {parcelas}x de R$ {valor_parcela:.2f}")
    print(f"Pagamento: {forma_pagamento}")
    

gerar_resumo_compra("Luiza", 300)
gerar_resumo_compra(
    cliente="Luiza",
    valor=1200,
    parcelas=6,
    forma_pagamento="Cartão de crédito"
)
gerar_resumo_compra(
    "Luiza", 1000, 5, "Cartão de débito"
)