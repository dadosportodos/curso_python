# Módulo 02 · Dois-pontos e indentação
# Não se preocupe com o if agora. Ele tem um módulo só dele (o 10).
# Aqui ele serve para mostrar como um bloco funciona.

temperatura = 32

if temperatura > 30:              # os dois-pontos abrem um bloco
    print("Está calor")           # 4 espaços: dentro do bloco
    print("Beba água")            # 4 espaços: dentro do bloco
print("Previsão encerrada")       # sem espaço: fora do bloco, sempre roda

# Blocos podem ficar um dentro do outro.
# Cada nível ganha mais 4 espaços.
if temperatura > 25:
    print("Dia quente")
    if temperatura > 30:
        print("Muito quente!")    # 8 espaços: bloco dentro de bloco
    print("Volta para o nível 1")
print("Volta para o nível 0")

# Saída com temperatura = 32:
# Está calor
# Beba água
# Previsão encerrada
# Dia quente
# Muito quente!
# Volta para o nível 1
# Volta para o nível 0
