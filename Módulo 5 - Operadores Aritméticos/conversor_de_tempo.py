# Entrada
total_segundos = int(input("Quantos segundos: "))

# Processamento
# Horas -> Minutos -> Segundos

horas = total_segundos // 3600
resto = total_segundos % 3600
minutos = resto // 60
segundos = resto % 60

# Saída
print(f"{total_segundos} segundos = {horas}h {minutos}min {segundos}s")