cor = (113, 56, 245)

print(cor[0])

print(cor[:2])
# Fatiamento (slicing), índices, len(), in, .sum(), .max(), .min()

r, g, b = cor
print(r)
print(g)
print(b)

cores = 124, 241
print(cores)
print(type(cores))

nota = ("NF-2031", 1889.90)

ponto = -8.05, -23.84

estado = ("PE", )

print(nota)
print(ponto)
print(estado)

print(type(nota))
print(type(ponto))
print(type(estado))


pedido = ("PED-101", "PE", 189.90, "pago")
print(pedido[0])
print(pedido[1])
print(pedido[-1])
print(pedido[1:3])
print(len(pedido))
print("PE" in pedido)


nota_emitida = ("NF-2031", 1899.90, "2026-11-04")
nota_atualizada = nota_emitida[:1] + (1.500, ) + nota_emitida[2:]
print()
print(nota_atualizada)

pedido = ("PED-101", "PE", 189.90, "pago")
codigo, estado, valor, status = pedido
codigo = "PED-102"
print(codigo)
print(estado)
print(valor)
print(status)


pedidos = [
    ("PED-101", "PE", 189.90),
    ("PED-102", "SP", 54.00),
    ("PED-103", "PE", 320.50)
]

for codigo, uf, valor in pedidos:
    print(f"{codigo} vai para {uf}: R$ {valor:.2f}")

# .count(), .index()

avaliacoes = (5, 4, 5, 5, 3, 1, 5, 4)
print(avaliacoes.count(5))

ETAPAS = ("carrinho", "endereço", "pagamento", "confirmação")
numero = ETAPAS.index("pagamento") + 1
print(f"Etapa {numero} de {len(ETAPAS)}")

avaliacoes = list(avaliacoes)
print(avaliacoes)
print(type(avaliacoes))

lista = ["carro", "moto"]
lista_agora_tupla = tuple(lista)
print(lista_agora_tupla)
print(type(lista_agora_tupla))