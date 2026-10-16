# Módulo 03 · Números: int e float

# int: números inteiros, positivos ou negativos
idade = 28
temperatura = -3
populacao = 1_000_000      # o _ só ajuda a ler. Vale 1000000
print(idade, temperatura, populacao)
print(2 ** 100)            # int não tem limite de tamanho

# float: números com casa decimal. Sempre com PONTO.
altura = 1.65
preco = 89.90
print(altura, preco)

# Divisão com / sempre dá float, mesmo quando a conta é exata
print(10 / 2)              # 5.0

# Pegadinha para quem escreve em português:
preco_errado = 3,14        # vírgula NÃO é casa decimal no Python!
print(preco_errado)        # (3, 14)  -> virou uma tupla, sem erro nenhum
print(type(preco_errado))  # <class 'tuple'>  (tuplas são o módulo 15)

# A conta mais famosa da computação
print(0.1 + 0.2)           # 0.30000000000000004
print(0.1 + 0.2 == 0.3)    # False
print(round(0.1 + 0.2, 2)) # 0.3  -> arredonde na hora de mostrar
