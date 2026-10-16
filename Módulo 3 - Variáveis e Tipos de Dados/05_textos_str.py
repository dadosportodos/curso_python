# Módulo 03 · Textos: str
# Texto sempre entre aspas. Simples ou duplas, tanto faz.

curso = "Python"
cidade = 'Recife'
print(curso, cidade)

# Use aspas duplas quando o texto tiver apóstrofo
sobrenome = "D'Ávila"
print(sobrenome)

# Número entre aspas é TEXTO
idade_texto = "28"
print(type(idade_texto))   # <class 'str'>

# Com texto, + junta e * repete
print("Py" + "thon")       # Python
print("ha" * 3)            # hahaha
print("10" + "5")          # 105  (juntou, não somou)

# len() conta os caracteres
print(len(curso))          # 6

# Misturar texto e número com + dá erro. Descomente para ver:
# print("10" + 5)          # TypeError: can only concatenate str (not "int") to str
# (Converter um tipo no outro é o assunto do módulo 9.)
