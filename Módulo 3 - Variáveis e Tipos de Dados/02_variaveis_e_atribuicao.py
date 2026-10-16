# Módulo 03 · Variáveis e atribuição
# Uma variável é um nome que aponta para um valor.
# O sinal = cria esse vínculo. Ele se chama "operador de atribuição".

nome = "Ana"
idade = 28
altura = 1.65
estuda = True

print(nome)
print(idade)
print(nome, "tem", idade, "anos")

# O lado direito é calculado PRIMEIRO.
# Só depois o resultado ganha o nome da esquerda.
total = 10 + 5 * 2
print(total)  # 20

# Variável pode receber o valor de outra variável
idade_ano_que_vem = idade + 1
print(idade_ano_que_vem)  # 29
