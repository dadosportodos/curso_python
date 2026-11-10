frutas = ['maçã', 'banana', 'uva']
frutas.append("laranja")
var1 = "mamão"
frutas.append(var1)
print(frutas)

frutas.insert(1, "goiaba")
print(frutas)

removido = frutas.pop()
print(frutas)
print(removido)

removido2 = frutas.remove("uva")
print(removido2)
print(frutas)

print(frutas.index("banana"))

frutas.append("maçã")
frutas.append("maçã")

print(frutas)

print(frutas.count("maçã"))

frutas_ordenado = sorted(frutas)
print(frutas_ordenado)

frutas.sort()

tamanho_frutas = len(frutas)
print(tamanho_frutas)

print()
print()
print()

print(frutas)
print(frutas[1])
print(frutas[3])

frutas[3] = "goiaba"
print(frutas)

frutas = [
    ["uva", "mamão"],
    ["banana", "maçã"],
    ["goiaba", "laranja"],
]

# .extend()
# .append()

frutas_adicionar = ["goiaba2", "banana3"]
print(frutas)
frutas.extend(frutas_adicionar)
print(frutas)

frutas4 = [
    ["maçã", "banana"],
    ["uva", "goiaba"]
]

goiaba = frutas4[1][1]
print(goiaba)

frutas4[0][1] = "laranja"
print(frutas4)

print()
print()
print()

vendas = [1200, 980, 1430, 1100, 2050, 2600, 1900,
1350, 1010, 1500, 1280, 2210, 2890, 2300]

print(f"7 primeiros itens: {vendas[:7]}")
print(f"7 últimos itens: {vendas[-7:]}")
print(f"Posição 3, 4, 5: {vendas[3:6]}")
print(f"A lista inteira: {vendas[:]}")
print(f"A lista inteira: {vendas}")

# .sum(), .max(), .min()

numeros = [412, 9214, 291, 210]
soma = sum(numeros)
valor_max = max(numeros)
valor_min = min(numeros)

print(f"Soma: {soma}")
print(f"Valor máximo: {valor_max}")
print(f"Valor mínimo: {valor_min}")