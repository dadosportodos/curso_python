# BREAK, CONTINUE, PASS

# BREAK
# LIMITE_SUSPEITO = 5000
# for numero_transacao in range(1, 6):
#     valor = float(input(f"Valor da transação {numero_transacao}: R$ "))
    
#     if valor > LIMITE_SUSPEITO:
#         print(f"Cartão bloqueado: R${valor:.2f}")
#         break
    
#     print(f"Aprovada: R${valor:.2f}")
    
# contador = 0
# while contador < 10:
#     contador += 1
    
#     if contador == 5:
#         break
    
#     print(contador)
# print("Loop encerrado")

# CONTINUE
# contador = 0
# while contador < 5:
#     contador += 1
    
#     if contador == 3:
#         continue
    
#     print(contador)

# enviados = 0

# for numero_email in range(1, 6):
#     email = input(f"Digite o e-mail {numero_email}: ")

#     if not email:
#         print("E-mail vazio. Pulando este registro.")
#         continue

#     if email == "teste@empresa.com":
#         print("Conta de teste. Pulando este registro.")
#         continue

#     print(f"Enviando cobrança para {email}")
#     enviados += 1

# print(f"Total de e-mails enviados: {enviados}")


# PASS

total = 0

for numero in range(1, 4):
    valor = float(input(f"Digite o valor {numero}: "))

    if valor < 0:
        pass  # ainda não implementamos uma ação para esse caso

    total += valor

print(f"Total com pass: {total}")
# print(f"Total ignorando negativos: {total}")