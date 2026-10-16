# ---------------------------------------------------------------------
# EXERCÍCIO: CAIXA ELETRÔNICO
#
# Enunciado (tente sozinho antes de ler a solução abaixo):
#   1. Pergunte um valor inteiro para sacar.
#   2. Calcule quantas notas de 100, 50, 20 e 10 o caixa entrega,
#      sempre usando a MAIOR nota possível primeiro.
#   3. Mostre quanto sobra, que não dá para sacar em notas.
#   Dica: // diz quantas notas; % diz quanto sobra.
#   Exemplo: 387 -> 3 de 100, 1 de 50, 1 de 20, 1 de 10, sobra R$ 7
# ---------------------------------------------------------------------
# Entrada
valor = int(input("Valor do saque: R$ "))

# Processamento
notas_100 = valor // 100
valor %= 100

notas_50 = valor // 50
valor %= 50

notas_20 = valor // 20
valor %= 20

notas_10 = valor // 10
valor %= 10

print(f"Notas de R$ 100: {notas_100}")
print(f"Notas de R$ 50: {notas_50}")
print(f"Notas de R$ 20: {notas_20}")
print(f"Notas de R$ 10: {notas_10}")
print(f"Sobra: R$ {valor}")