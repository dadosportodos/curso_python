# Módulo 03 · Descobrindo o tipo: type() e isinstance()

# type() responde: "qual é o tipo disso?"
print(type(17))       # <class 'int'>
print(type(17.0))     # <class 'float'>
print(type("17"))     # <class 'str'>
print(type(True))     # <class 'bool'>
print(type(None))     # <class 'NoneType'>

# Quem tem tipo é o VALOR, não a variável.
# O mesmo nome pode apontar para valores de tipos diferentes:
x = 10
print(type(x))        # <class 'int'>
x = "dez"
print(type(x))        # <class 'str'>

# isinstance() responde sim ou não: "isso é desse tipo?"
preco = 89.90
print(isinstance(preco, float))          # True
print(isinstance(preco, int))            # False
print(isinstance(preco, (int, float)))   # True -> é um OU outro?

# Curiosidade: para o Python, bool é um tipo especial de int
print(isinstance(True, int))             # True
print(True + True)                       # 2
print(type(True) == int)                 # False -> type() é mais rigoroso
