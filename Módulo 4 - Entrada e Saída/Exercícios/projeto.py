# ENTRADA
nome_restaurante = input("Digite o nome do restaurante: ")

conta = float(input("Valor da conta (use ponto): "))

qtd_pessoas = int(input("Quantidade de pessoas: "))

print("-" * 32)
# Processamento
gorjeta = conta * 0.10
total = conta + gorjeta
por_pessoa = total / qtd_pessoas

# Saída
print(f"Restaurante:  {nome_restaurante}")
print(f"Conta:        R${conta:.2f}")
print(f"Gorjeta 10%:  R${gorjeta:.2f}")
print(f"Total:        R${total:.2f}")
print("-" * 32)
print(f"Cada um paga: R${por_pessoa:.2f}")