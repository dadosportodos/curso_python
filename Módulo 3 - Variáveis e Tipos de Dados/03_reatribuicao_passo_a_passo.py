# Módulo 03 · Reatribuição
# Dar um valor novo para um nome que já existe.
# O valor antigo é esquecido. Acompanhe o saldo linha a linha.

saldo = 50              # saldo vale 50
print(saldo)            # 50

saldo = saldo + 10      # lado direito: 50 + 10 = 60. saldo vale 60
print(saldo)            # 60

saldo = saldo - 25      # lado direito: 60 - 25 = 35. saldo vale 35
print(saldo)            # 35

saldo = 0               # valor novo, sem conta nenhuma
print(saldo)            # 0

# A ordem importa: o Python lê de cima para baixo.
# Descomente as duas linhas abaixo e rode:
# print(total)          # NameError: name 'total' is not defined
# total = 10            # total só passa a existir AQUI
