# Entrada
nota = float(input("Nota final (0 a 10): "))
frequencia = int(input("Frequência (%): "))

# Processamento
# APROVACÃO NOTA >= 7 E FREQUENCAI >= 75 (OK)
# RECUPERAÇÃO NOTA ENTRE 5 E 7 E FREQUENCIA >= 75 (OK)
# REPROVADO -> NEGACAO DO APROVADO OU RECUPERACAO)

frequencia_ok = frequencia >= 75
aprovado = nota >= 7 and frequencia_ok
recuperacao =  5 <= nota < 7 and frequencia_ok # nota >= 5 and nota < 7
reprovado = not (aprovado or recuperacao)
# reprovado = not aprovado and not recuperacao

# Saída
print(f"Aprovado?: {aprovado}")
print(f"Recuperação?: {recuperacao}")
print(f"Reprovado?: {reprovado}")