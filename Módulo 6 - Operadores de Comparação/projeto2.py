# Entrada
nota = float(input("Nota final (0 a 10): "))
frequencia = int(input("Frequência (%): "))

# Processamento
nota_valida = 0 <= nota <= 10
passou_na_nota = nota >= 7
passou_na_frequencia = frequencia >= 75

# Saída
print(f"Nota válida?: {nota_valida}")
print(f"Nota 7 ou maior?: {passou_na_nota}")
print(f"Frequencia 75 ou mais?: {passou_na_nota}")