def calcular_comissao(venda):
    taxa = 0.05
    comissao = venda * taxa
    return comissao

valor = calcular_comissao(2000)

# print(f"Comissão: R${valor:.2f}")

TAXA_CARTAO = 0.0349
def calcular_taxa(valor):
    return valor * TAXA_CARTAO

taxa = calcular_taxa(1000)
# print(f"Taxa sobre R$1000: R$ {taxa:.2f}")

# Ler uma variável global e criar uma variável local

moeda = "BRL"

def gerar_fatura_exterior():
    moeda = "USD"
    print(f"Dentro:{moeda}")
    
# gerar_fatura_exterior()
# print(f"Fora: {moeda}")

# total_vendas = 0
# def registrar_venda(valor):
#     total_vendas = total_vendas + valor
    
# registrar_venda(150)
# print(registrar_venda)


def montar_email(cliente):
    saudacao = f"Olá, {cliente}!"

    def corpo(pedido):
        return f"{saudacao} Seu pedido {pedido} saiu."

    return corpo("PED-101")


# print(montar_email("Ana"))



TAXA_MARKETPLACE = 0.10

def gerar_relatorio(vendas):
    titulo = f"Relatório ({len(vendas)} vendas)"

    def formatar(valor):
        liquido = valor * (1 - TAXA_MARKETPLACE)
        return f"{titulo} · R$ {liquido:.2f}"

    for venda in vendas:
        print(formatar(venda))


# gerar_relatorio([100, 250])


total = 0

for venda in [100, 250, 80]:
    total += venda

# print(f"Total: {total}")

media = sum([100, 250, 80]) / 3

# print(f"Média: {media}")



# global, nonlocal e objetos

total_vendas = 0
def registrar_venda(valor):
    global total_vendas

    total_vendas = total_vendas + valor


# registrar_venda(150)
# registrar_venda(80)

# print(f"Total do dia: {total_vendas}")




def somar_venda(total, valor):
    return total + valor
total_do_dia = 0

total_do_dia = somar_venda(total_do_dia, 150)
total_do_dia = somar_venda(total_do_dia, 80)

# print(total_do_dia)



def criar_gerador_ids(prefixo):
    contador = 0

    def proximo_id():
        nonlocal contador

        contador += 1

        return f"{prefixo}-{contador:03d}"

    return proximo_id

gerar_pedido = criar_gerador_ids("PED")
gerar_nota = criar_gerador_ids("NF")

print(gerar_pedido())
print(gerar_pedido())
print(gerar_nota())
