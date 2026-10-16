
# Módulo 03 · bool e None

# bool: só dois valores possíveis, True e False (com maiúscula)
esta_logado = True
tem_desconto = False
print(esta_logado, tem_desconto)

# Toda comparação devolve um bool
idade = 20
print(idade >= 18)         # True
print(type(idade >= 18))   # <class 'bool'>

# Cuidado: "True" entre aspas é texto, não bool
print(type("True"))        # <class 'str'>

# None: "ainda não tem valor"
nota_prova = None          # o aluno ainda não fez a prova
nota_outra = 0             # o aluno fez a prova e tirou zero
print(nota_prova, nota_outra)
print(type(nota_prova))    # <class 'NoneType'>

# Para perguntar se algo é None, use "is"
print(nota_prova is None)  # True
print(nota_outra is None)  # False
