# =====================================================================
#  Fundamentos de Python · Módulo 04 · Entrada e saída de dados
#  Código completo da aula: print(), sep, end, input(), conversão,
#  f-strings, entrada → processamento → saída, projeto e exercício.
#
#  Como usar: rode o arquivo inteiro. Ele vai fazer algumas perguntas
#  no terminal (parte 2 e parte 4). Os trechos que dão erro estão
#  comentados: descomente um por vez para ver a mensagem.
#
#  Testado no Python 3.13.
# =====================================================================


# ---------------------------------------------------------------------
# PARTE 1 · SAÍDA: print()
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 1 · SAÍDA")
print("=" * 50)

# print() mostra informações na tela.
# Vários valores separados por vírgula: o print coloca um espaço entre eles.
print("Ana", 28, 1.65, True)          # Ana 28 1.65 True

# print() vazio pula uma linha
print()

# sep: o que vai ENTRE os valores (o padrão é um espaço " ")
print("10", "10", "2026", sep="/")      # 10/10/2026
print("a", "b", "c", sep="")            # abc
print("Python", "SQL", "Pandas", sep=" | ")  # Python | SQL | Pandas

# end: o que vai no FIM do print (o padrão é "\n", a quebra de linha)
print("Carregando", end="")
print("...", end=" ")
print("pronto!")                        # Carregando... pronto!

# sep e end juntos
print("A", "B", "C", sep="-", end="!\n")  # A-B-C!

# \n dentro de um texto também quebra a linha
print("Linha 1\nLinha 2")
print()


# ---------------------------------------------------------------------
# PARTE 2 · ENTRADA: input()
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 2 · ENTRADA")
print("=" * 50)

# input() mostra a mensagem, ESPERA a pessoa digitar e apertar Enter,
# e devolve o que foi digitado. Deixe um espaço no fim da mensagem.
nome = input("Qual é o seu nome? ")
print("Prazer,", nome)

# input() SEMPRE devolve texto (str), mesmo que a pessoa digite um número
idade_texto = input("Quantos anos você tem? ")
print(type(idade_texto))                # <class 'str'>

# Por isso, isso aqui dá erro. Descomente para ver:
# print(idade_texto + 1)
# TypeError: can only concatenate str (not "int") to str

# A solução: converter na hora da entrada.
# Lê de dentro para fora: primeiro o input, depois o int.
# (Conversão de tipos tem um módulo inteiro só dela, o 9.)
idade = int(idade_texto)
print("Ano que vem você terá", idade + 1, "anos")

# O jeito mais comum é fazer tudo numa linha só:
# altura = float(input("Sua altura em metros: "))

# Quando a conversão não dá certo. Descomente uma por vez:
# int("abc")     # ValueError: invalid literal for int() with base 10: 'abc'
# int("1.75")    # ValueError: int não aceita casa decimal
# float("1,75")  # ValueError: could not convert string to float: '1,75'
#                # vírgula de novo! No Python, decimal é com ponto.
print()


# ---------------------------------------------------------------------
# PARTE 3 · FORMATANDO MENSAGENS
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 3 · FORMATAÇÃO")
print("=" * 50)

produto = "Caderno"
preco = 89.90
quantidade = 3

# Jeito 1: vírgula. Fácil, mas o espaço automático às vezes atrapalha.
print("Produto:", produto, "!")                  # Produto: Caderno !

# Jeito 2: + (concatenação). Só funciona com texto.
print("Produto: " + produto + "!")               # Produto: Caderno!
# print("Quantidade: " + quantidade)             # TypeError
print("Quantidade: " + str(quantidade))          # str() converte para texto

# Jeito 3: f-string. Um f antes das aspas e as variáveis entre { }.
print(f"Produto: {produto}!")                    # Produto: Caderno!
print(f"{quantidade} x {produto}")               # 3 x Caderno

# Dentro das { } pode ter conta
print(f"Total: {preco * quantidade}")            # Total: 269.70000000000005

# :.2f formata com 2 casas decimais (e resolve o problema acima)
print(f"Total: {preco * quantidade:.2f}")        # Total: 269.70

# Outros formatos úteis
pi = 3.14159
print(f"{pi:.1f}")                               # 3.1
print(f"{pi:.0f}")                               # 3
print(f"{1234567.891:,.2f}")                     # 1,234,567.89 (padrão americano)
print(f"{0.256:.1%}")                            # 25.6%

# Erro clássico: esquecer o f. O Python mostra as chaves como texto.
print("Produto: {produto}")                      # Produto: {produto}
print()


# ---------------------------------------------------------------------
# PARTE 4 · PROJETO: DIVISOR DE CONTA
# Entrada → Processamento → Saída
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 4 · PROJETO: DIVISOR DE CONTA")
print("=" * 50)

# ENTRADA: o que o programa precisa saber
restaurante = input("Nome do restaurante: ")
conta = float(input("Valor da conta (use ponto): "))
pessoas = int(input("Quantas pessoas? "))

# PROCESSAMENTO: as contas
gorjeta = conta * 0.10
total = conta + gorjeta
por_pessoa = total / pessoas

# SAÍDA: o resultado, bem apresentado
print()
print("-" * 32)
print(f"Restaurante: {restaurante}")
print(f"Conta:       R$ {conta:.2f}")
print(f"Gorjeta 10%: R$ {gorjeta:.2f}")
print(f"Total:       R$ {total:.2f}")
print("-" * 32)
print(f"Cada um paga R$ {por_pessoa:.2f}")
print()


# ---------------------------------------------------------------------
# PARTE 5 · EXERCÍCIO: CONVERSOR DE TEMPERATURA
#
# Enunciado (tente sozinho antes de ler a solução abaixo):
#   1. Pergunte o nome da pessoa.
#   2. Pergunte uma temperatura em graus Celsius (pode ter decimal).
#   3. Converta para Fahrenheit: F = C * 9 / 5 + 32
#   4. Mostre: "Ana, 25.0 °C são 77.0 °F" (com 1 casa decimal)
#   5. Bônus: numa última linha, mostre só os dois números
#      separados por " | " usando sep. Ex.: 25.0 | 77.0
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 5 · EXERCÍCIO: CONVERSOR DE TEMPERATURA")
print("=" * 50)

# ----- SOLUÇÃO -----
# Entrada
pessoa = input("Seu nome: ")
celsius = float(input("Temperatura em °C: "))

# Processamento
fahrenheit = celsius * 9 / 5 + 32

# Saída
print(f"{pessoa}, {celsius:.1f} °C são {fahrenheit:.1f} °F")
print(f"{celsius:.1f}", f"{fahrenheit:.1f}", sep=" | ")   # bônus
