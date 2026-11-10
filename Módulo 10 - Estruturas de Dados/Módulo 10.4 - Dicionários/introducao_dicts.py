aluno = {
    "nome":  "Ana",
    "idade": 22,
    "curso": "Engenharia de Dados",
    "nota": 9.5
}

# print(aluno["nota"])
# print(aluno.get("estado", "Estado não preenchido"))

# aluno["nota"] = 10
# print(aluno["nota"])

# del aluno["idade"]
# print(aluno)

# print("curso" in aluno)

# print(aluno.items())

# aluno.update({"estado": "Pernambuco"})
# print(aluno)


produto = {
    "sku": "CAM-P-PRETO",
    "nome": "Camiseta preta P",
    "preco": 79.90,
    "estoque": 12  
}

print(produto)

cadastro = {}
print(cadastro)

# Acessar os valores
print(produto["nome"])
print(produto["preco"])

produto["preco"] = 69.90
print(produto["preco"])

duplicada = {"uf": "PE", "uf": "SP"}
print(duplicada)

# Incluir ou remover chaves
produto["desconto"] = 0.10
print(produto)

del produto["desconto"]
print(produto)

estoque_removido = produto.pop("estoque")
print(estoque_removido)
print(produto)

print("preco" in produto)   
print("estoque" in produto)

# Percorrer: keys(), values(), items()

estoque = {"camiseta": 12, "caneca": 0, "bone": 5}

for produto in estoque.keys():
    print(produto)
    
for quantidade in estoque.values():
    print(quantidade)
    
for produto, quantidade in estoque.items():
    print(f"{produto}: {quantidade}")
    

# .get()
pedido = {"id": "PED-101", 
          "valor": 189.90}

print(pedido.get("Cupom", "Sem cupom"))

# .update()
cadastro = {"nome": "Ana", 
            "email": "ana@email.com"}

formulario = {
    "email": "ana.lima@email.com",
    "telefone": "81 99999-0000"
}

cadastro.update(formulario)
# print(cadastro)

# setdefault()

configuracoes = {"tema": "escuro", 
                 "idioma": "pt-BR"}

# dicionario.setdefault(chave, valor_padrao)
tema = configuracoes.setdefault("tema", "claro")
# print(tema)
# print(configuracoes)

notificacoes = configuracoes.setdefault("notificacoes", True)

# print(notificacoes)
# print(configuracoes)

# Padrão de contagem com o .get()
estados = ["PE", "SP", "PE", "RJ", "PE"]
contagem = {}

for estado in estados:
    # 1º Iteração: Estado = "PE"
    contagem[estado] = contagem.get(estado, 0) + 1
    # "PE": 1
    
print(contagem)

# Padrão de agrupamento com setdefault()
vendas = [
    ("PED-101", "PE"),
    ("PED-102", "SP"),
    ("PED-103", "PE")
]

# {"PE": ["PED-101", "PED-103"], 
# "SP": ["PED-102"]}

por_estado = {}

for codigo, estado in vendas:
    # codigo = "PED-101", estado = "PE"
    por_estado.setdefault(estado, []).append(codigo)

print(por_estado)

# Dicionários Aninhados
resposta_api = {
    "id": "PED-101",
    "cliente": {
        "nome": "Ana",
        "endereco": {"cidade": "Recife", "uf": "PE"}
    },
    "itens": [
        {"sku": "CAM-P", "qtd": 2, "preco": 79.90},
        {"sku": "CAN-01", "qtd": 1, "preco": 39.90}
    ]
}

print(resposta_api["id"])
print(resposta_api["cliente"]["nome"])
print(resposta_api["cliente"]["endereco"]["cidade"])

total = 0
for item in resposta_api["itens"]:
    total += item["qtd"] * item["preco"] 
    # 1º Iteração = total = 0 + 2 * 79.90 = 159.8
    # 2º Iteração = total = 159.8 + 1 * 39.90 = 199.7
print(f"Total: R$ {total:.2f}")

# Acesso seguro a campos aninhados que podem não existir.
cliente = resposta_api.get("cliente", {})
print(cliente)
endereco = cliente.get("endereco", {})
print(endereco)
print(endereco.get("cep", "sem CEP"))


# Combinar dicionários com **

PADRAO = {
    "tema": "claro",
    "idioma": "pt-BR",
    "notificacoes": True
}

escolhas = {
    "tema": "escuro"
}

# ** (DESEMPACOTAR os elementos de um dicionário dentro de outro dicionário)

config = {**PADRAO, **escolhas}
print(config)