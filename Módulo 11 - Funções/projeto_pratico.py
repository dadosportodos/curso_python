"""
PROJETO PRÁTICO: AVISOS AUTOMÁTICOS DE PEDIDOS

O programa percorre os pedidos do dia e gera uma notificação
de acordo com o status de cada pedido.

Cada função tem uma responsabilidade:
1. imprimir_cabecalho_avisos: mostra o título.
2. notificar_cliente: simula o envio da notificação.
3. avisar_pedido: escolhe a mensagem conforme o status.

Requer Python 3.10 ou superior por utilizar match/case.
"""


# 4.1 — DADOS DE ENTRADA
pedidos = [
    {
        "id": "PED-101",
        "cliente": "Ana",
        "status": "enviado",
        "rastreio": "BR123",
        "canal": "whatsapp"
    },
    {
        "id": "PED-102",
        "cliente": "Bruno",
        "status": "atrasado",
        "dias": 3
    },
    {
        "id": "PED-103",
        "cliente": "Carla",
        "status": "entregue"
    },
    {
        "id": "PED-104",
        "cliente": "",
        "status": "enviado",
        "rastreio": "BR456"
    },
    {
        "id": "PED-105",
        "cliente": "Diego",
        "status": "extraviado"
    }
]


# 1. Criar função para imprimir o cabeçalho
#   Parâmetros: titulo e largura (padrão 40)
def imprimir_cabecalho(titulo, largura=40):
    print("=" * largura)
    print(titulo)
    print("=" * largura)



# 2. Criar função para escolher a mensagem pelo status
#   Usar match/case.
#   Retornar uma mensagem diferente para cada status:
#   enviado, atrasado e entregue.
#   Se o status não existir, retornar None.
def montar_mensagem(pedido):
    match pedido["status"]:
        case "enviado":
            return f"seu pedido saiu! Rastreio: {pedido['rastreio']}"
        case "atrasado":
            return f"seu pedido atrasou {pedido['dias']} dias. Desculpa!"
        case "entregue":
            return "chegou! Conta pra gente o que achou?"
        case _:
            return None

# 3. Criar função para notificar o cliente
#   Parâmetros: nome, mensagem e canal (padrão "email").
#   O canal deve ser somente nomeado.
#   Simular o envio usando print().
def notificar_cliente(nome, mensagem, *, canal="e-mail"):
    print(f"[{canal}] {nome}, {mensagem}")



# 4. Processar os pedidos
# - Imprimir o cabeçalho.
# - Percorrer todos os pedidos.
# -     Verificar se o cliente possui nome.
# -     Se não possuir, avisar e pular para o próximo.
# -     Obter a mensagem chamando montar_mensagem().
# -     Se retornar None, avisar o suporte.
# -     Caso contrário, chamar notificar_cliente().

def processar_pedidos(pedidos, titulo):
    imprimir_cabecalho(titulo)
    for pedido in pedidos:
        if not pedido["cliente"]:
            print(f"{pedido["id"]}: pedido sem nome. Revisar cadastro.")
            continue
        
        mensagem = montar_mensagem(pedido)
        if mensagem is None:
            print(f"{pedido['id']}: status sem mensagem. Avisar suporte.")
        else:
            canal = pedido.get("canal", "e-mail")
            notificar_cliente(
                pedido["cliente"],
                mensagem,
                canal=canal
            )
    
processar_pedidos(pedidos, "AVISOS DO DIA")

