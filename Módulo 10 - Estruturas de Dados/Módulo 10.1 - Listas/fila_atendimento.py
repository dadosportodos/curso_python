# DESAFIO: A FILA DO ATENDIMENTO

fila = ["Ana", "Bruno", "Carla"]

# Regras:
# 1. Diego chega e entra no fim.
# 2. Dona Rita (60+) chega e tem prioridade.
# 3. Bruno desiste.
# 4. Atenda as duas primeiras pessoas.
# 5. Eduardo pede para sair, mas não está na fila.
# 6. Mostre quantas pessoas faltam e quem é a próxima.


# 1. Diego entra no fim.
fila.append("Diego")
print(fila)


# 2. Dona Rita entra no início, com prioridade.
fila.insert(0, "Dona Rita (60+)")
print(fila)

# 3. Bruno desiste.
fila.remove("Bruno")
print(fila)

# 4. Atender as duas primeiras pessoas.
for _ in range(2):
    atendido = fila.pop(0)
    print(f"Atendido: {atendido}")


# 5. Eduardo quer sair. Validar antes de remover.
desistente = "Eduardo"
if desistente not in fila:
    print(f"{desistente} não está na fila")
else:
    fila.remove(desistente)


# 6. Mostrar quantas pessoas faltam e a próxima.
if len(fila) > 0:
    print(f"Faltam {len(fila)} pessoas. Próxima: {fila[0]}")
else:
    print(f"Não há mais pessoas na fila")
    
# Saída esperada:
# Atendendo: Dona Rita (60+)
# Atendendo: Ana
# Eduardo não está na fila
# Faltam 2 pessoas. Próxima: Carla