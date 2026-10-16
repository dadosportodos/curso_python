# =====================================================================
#  Fundamentos de Python · Módulo 06 · Operadores de comparação
#  Código completo da aula: True e False, == e !=, > < >= <=,
#  comparação de textos, comparações encadeadas, projeto e exercício.
#
#  Como usar: rode o arquivo inteiro. Ele vai fazer perguntas no
#  terminal nas partes 6 e 7. Os trechos que dão erro estão
#  comentados: descomente um por vez para ver a mensagem.
#
#  Testado no Python 3.13.
# =====================================================================


# ---------------------------------------------------------------------
# PARTE 1 · TODA COMPARAÇÃO RESPONDE True OU False
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 1 · O RESULTADO É UM bool")
print("=" * 50)

print(5 > 3)           # True
print(5 < 3)           # False
print(type(5 > 3))     # <class 'bool'>

# Dá para guardar a resposta numa variável
idade = 20
maior_de_idade = idade >= 18
print(maior_de_idade)  # True

# As contas acontecem ANTES da comparação
print(2 + 3 > 4)       # True  (5 > 4)
print(10 / 2 == 5)     # True  (5.0 == 5)
print(18 % 2 == 0)     # True  (é par)
print()


# ---------------------------------------------------------------------
# PARTE 2 · IGUALDADE (==) E DIFERENÇA (!=)
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 2 · == E !=")
print("=" * 50)

# Um = guarda um valor. Dois == perguntam se é igual.
x = 5          # x RECEBE 5 (atribuição, módulo 3)
print(x == 5)  # x É IGUAL a 5? True

print(idade == 18)   # False
print(idade != 18)   # True  (!= quer dizer "é diferente de")

# Número com número: o tipo não importa, o valor sim
print(5 == 5.0)      # True

# Texto com número: nunca são iguais
print("5" == 5)      # False

# Texto com texto: maiúscula faz diferença (módulo 2)
print("ana" == "Ana")        # False
print("Python" != "python")  # True

# O float da aula 3 aparece de novo
print(0.1 + 0.2 == 0.3)                 # False
print(round(0.1 + 0.2, 2) == 0.3)       # True -> arredonde antes de comparar

# Sinal que não existe no Python. Descomente para ver:
# print(3 <> 4)  # SyntaxError: invalid syntax. Maybe you meant '!=' ...
print()


# ---------------------------------------------------------------------
# PARTE 3 · MAIOR, MENOR, MAIOR OU IGUAL, MENOR OU IGUAL
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 3 · > < >= <=")
print("=" * 50)

print(10 > 9)    # True
print(10 < 9)    # False

# >= e <= incluem o próprio número
print(18 >= 18)  # True
print(18 > 18)   # False
print(17 <= 18)  # True

# A ordem dos símbolos importa: primeiro o > ou <, depois o =
# Descomente para ver:
# print(3 => 4)  # SyntaxError
# print(3 =< 4)  # SyntaxError
print()


# ---------------------------------------------------------------------
# PARTE 4 · COMPARANDO TEXTOS
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 4 · TEXTOS")
print("=" * 50)

# O Python compara texto letra por letra, da esquerda para a direita,
# como um dicionário
print("abc" < "abd")          # True  (c vem antes de d)
print("banana" > "abacaxi")   # True  (b vem depois de a)
print("casa" < "casamento")   # True  (o mais curto vem antes)

# Por trás, cada caractere tem um número (ord mostra qual)
print(ord("1"), ord("9"))     # 49 57
print(ord("A"), ord("a"))     # 65 97

# O mistério da aula passada: compara "1" com "9", e 49 < 57
print("10" < "9")             # True
print(10 < 9)                 # False -> número compara valor

# Maiúsculas vêm ANTES de todas as minúsculas
print("Zebra" < "abacaxi")    # True  (90 < 97)

# Letras com acento vêm DEPOIS de todas as letras sem acento
print(ord("á"), ord("z"))     # 225 122
print("ábaco" > "zebra")      # True

# Texto com número não dá para comparar com < ou >.
# Descomente para ver:
# print("5" < 5)  # TypeError: '<' not supported between instances of 'str' and 'int'
print()


# ---------------------------------------------------------------------
# PARTE 5 · COMPARAÇÕES ENCADEADAS
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 5 · ENCADEADAS")
print("=" * 50)

# Igual na matemática: 0 ≤ nota ≤ 10
nota = 8.5
print(0 <= nota <= 10)   # True -> a nota é válida?

x = 15
print(10 < x < 20)       # True  (x está entre 10 e 20)
x = 25
print(10 < x < 20)       # False

# Também funciona com ==
a = 5
b = 5
c = 5
print(a == b == c)       # True -> os três são iguais

# Isso aqui funciona, mas confunde quem lê. Evite:
print(1 < 3 > 2)         # True (1 < 3 e 3 > 2)
print()


# ---------------------------------------------------------------------
# PARTE 6 · PROJETO: VERIFICADOR DE APROVAÇÃO
# Entrada → Processamento → Saída
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 6 · PROJETO: VERIFICADOR DE APROVAÇÃO")
print("=" * 50)

# ENTRADA
nota = float(input("Nota final (0 a 10): "))
frequencia = int(input("Frequência (%): "))

# PROCESSAMENTO
nota_valida = 0 <= nota <= 10
passou_na_nota = nota >= 7
passou_na_frequencia = frequencia >= 75

# SAÍDA
print(f"Nota válida?            {nota_valida}")
print(f"Nota 7 ou mais?         {passou_na_nota}")
print(f"Frequência 75% ou mais? {passou_na_frequencia}")
# Exemplo com 8.5 e 70: True, True, False
print()


# ---------------------------------------------------------------------
# PARTE 7 · EXERCÍCIO: VALIDADOR DE SENHA
#
# Enunciado (tente sozinho antes de ler a solução abaixo):
#   1. Peça uma senha.
#   2. Peça para digitar a senha de novo (confirmação).
#   3. Mostre True ou False para cada regra:
#      - a senha tem 8 caracteres ou mais? (use len, do módulo 3)
#      - a senha é diferente de "12345678"?
#      - a confirmação é igual à senha?
# ---------------------------------------------------------------------
print("=" * 50)
print("PARTE 7 · EXERCÍCIO: VALIDADOR DE SENHA")
print("=" * 50)

# ----- SOLUÇÃO -----
# Entrada
senha = input("Crie uma senha: ")
confirmacao = input("Repita a senha: ")

# Processamento
tamanho_ok = len(senha) >= 8
nao_e_obvia = senha != "12345678"
confere = confirmacao == senha

# Saída
print(f"8 caracteres ou mais? {tamanho_ok}")
print(f"Não é 12345678?       {nao_e_obvia}")
print(f"Confirmação confere?  {confere}")
