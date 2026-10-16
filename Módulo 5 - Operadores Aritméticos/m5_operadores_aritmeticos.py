# =====================================================================
#  Fundamentos de Python · Módulo 05 · Operadores aritméticos
#  Código completo da aula: + - * /, // e %, **, precedência,
#  parênteses, atribuição composta, projeto e exercício.
#
#  Como usar: rode o arquivo inteiro. Ele vai fazer perguntas no
#  terminal nas partes 5 e 6. Os trechos que dão erro estão
#  comentados: descomente um por vez para ver a mensagem.
#
#  Testado no Python 3.13.
# =====================================================================


# ---------------------------------------------------------------------
# PARTE 1 · OS QUATRO DE SEMPRE: + - * /
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 1 · + - * /")
print("=" * 50)

# Adição e subtração
print(8 + 2)          # 10
print(8 - 2)          # 6
print(5 - 2.5)        # 2.5

# int com float vira float
print(8 + 2.0)        # 10.0
print(type(8 + 2.0))  # <class 'float'>

# Com texto, + junta e * repete (módulo 3)
print("Py" + "thon")  # Python
print("ha" * 3)       # hahaha

# Multiplicação
print(4 * 3)          # 12
print(2.5 * 2)        # 5.0

# Divisão com / SEMPRE devolve float, mesmo quando a conta é exata
print(10 / 2)         # 5.0
print(7 / 2)          # 3.5
print(10 / 3)         # 3.3333333333333335

# Dividir por zero dá erro. Descomente para ver:
# print(5 / 0)        # ZeroDivisionError: division by zero
print()


# ---------------------------------------------------------------------
# PARTE 2 · DIVISÃO INTEIRA (//) E MÓDULO (%)
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 2 · // E %")
print("=" * 50)

# 7 pedaços de pizza para 2 pessoas
pedacos = 7
pessoas = 2
print(pedacos / pessoas)    # 3.5 -> alguém teria que cortar um pedaço
print(pedacos // pessoas)   # 3   -> quantos pedaços INTEIROS cada um leva
print(pedacos % pessoas)    # 1   -> quantos pedaços SOBRAM

# Os dois juntos: 125 segundos são quantos minutos e segundos?
segundos = 125
print(segundos // 60, "min e", segundos % 60, "s")   # 2 min e 5 s

# Usos clássicos do %
print(17 % 2)    # 1 -> ímpar (resto 1 na divisão por 2)
print(18 % 2)    # 0 -> par   (resto 0)
print(234 % 10)  # 4 -> o último dígito de um número
print(25 % 24)   # 1 -> 25 horas depois da meia-noite, o relógio marca 1h

# Com float, // dá um float "redondo"
print(7.5 // 2)  # 3.0
print(7.5 % 2)   # 1.5

# Curiosidade: // arredonda para BAIXO, não só corta
print(-7 // 2)   # -4 (e não -3)

# Também não dá para dividir por zero aqui:
# print(5 // 0)  # ZeroDivisionError: integer division or modulo by zero
# print(5 % 0)   # ZeroDivisionError: integer modulo by zero
print()


# ---------------------------------------------------------------------
# PARTE 3 · EXPONENCIAÇÃO (**)
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 3 · **")
print("=" * 50)

print(2 ** 3)     # 8    -> 2 * 2 * 2
print(2 ** 10)    # 1024
print(9 ** 0.5)   # 3.0  -> elevar a 0.5 é tirar a raiz quadrada
print(2 ** -1)    # 0.5  -> expoente negativo é 1 dividido pela potência

# Pegadinha de quem vem do Excel: no Python, ^ NÃO é potência
print(2 ^ 3)      # 1 (o ^ faz outra coisa, uma operação com bits)
print()


# ---------------------------------------------------------------------
# PARTE 4 · PRECEDÊNCIA E PARÊNTESES
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 4 · PRECEDÊNCIA")
print("=" * 50)

# Ordem: 1º  **
#        2º  sinal negativo (-x)
#        3º  *  /  //  %   (da esquerda para a direita)
#        4º  +  -          (da esquerda para a direita)

print(2 + 3 * 4)            # 14  (a multiplicação vem antes)
print((2 + 3) * 4)          # 20  (parênteses vêm antes de tudo)

# Passo a passo: 1 + 2 * 3 - 4 / 2
#   1 + 6 - 4 / 2
#   1 + 6 - 2.0
#   7 - 2.0
#   5.0
print(1 + 2 * 3 - 4 / 2)    # 5.0

# Mesmo nível: da esquerda para a direita
print(10 - 4 - 3)           # 3   ((10 - 4) - 3)

# A exceção: ** vai da DIREITA para a ESQUERDA
print(2 ** 3 ** 2)          # 512  (2 ** 9)
print((2 ** 3) ** 2)        # 64   (8 ** 2)

# Outra pegadinha: ** vem antes do sinal negativo
print(-2 ** 2)              # -4   (-(2 ** 2))
print((-2) ** 2)            # 4

# Média de três notas: sem parênteses, a conta sai errada
nota1 = 7
nota2 = 8.5
nota3 = 9
print(nota1 + nota2 + nota3 / 3)            # 18.5  -> errado!
print((nota1 + nota2 + nota3) / 3)          # 8.166666666666666
print(f"{(nota1 + nota2 + nota3) / 3:.1f}") # 8.2
print()


# ---------------------------------------------------------------------
# PARTE 5 · ATRIBUIÇÃO COMPOSTA (+=, -=, *=, /=, //=, %=, **=)
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 5 · ATRIBUIÇÃO COMPOSTA")
print("=" * 50)

# n += 5 é um atalho para n = n + 5
n = 10
n += 5    # n = n + 5   -> 15
print(n)
n -= 3    # n = n - 3   -> 12
print(n)
n *= 2    # n = n * 2   -> 24
print(n)
n /= 4    # n = n / 4   -> 6.0 (a divisão / vira float)
print(n)
n //= 2   # n = n // 2  -> 3.0
print(n)
n **= 2   # n = n ** 2  -> 9.0
print(n)
n %= 3    # n = n % 3   -> 0.0
print(n)

# Exemplo prático: placar de um jogo
pontos = 0
pontos += 10   # acertou uma pergunta
pontos += 10   # acertou outra
pontos -= 5    # errou uma
print("Pontos:", pontos)   # 15

# No Python NÃO existe ++. Descomente para ver:
# pontos++     # SyntaxError: invalid syntax
pontos += 1    # é assim que se soma 1

# A variável precisa existir antes:
# total += 1   # NameError: name 'total' is not defined
print()
