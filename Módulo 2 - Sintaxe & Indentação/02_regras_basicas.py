# Módulo 02 · Regras básicas de escrita

# Regra 1: uma instrução por linha
print("Primeira linha")
print("Segunda linha")

# Regra 2: o Python lê de cima para baixo
print("Eu apareço primeiro")
print("Eu apareço depois")

# Regra 3: tudo que abre, fecha
print("parênteses e aspas sempre em par")

# Regra 4: espaço DENTRO da linha é livre...
print("oi")
print(  "oi"  )   # funciona igual, só fica mais feio

# ...mas espaço no COMEÇO da linha tem significado.
# Se você colocar espaços antes do print abaixo, o Python reclama:
# IndentationError: unexpected indent
print("sem espaço no começo")

# Dá para usar ; para pôr duas instruções na mesma linha,
# mas quase ninguém faz isso. Fica difícil de ler.
print("a"); print("b")
