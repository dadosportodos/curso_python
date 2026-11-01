saldo = 1000.00
pagamento = 150.00
meses = 0
JUROS = 0.08
LIMITE_MESES = 24

while saldo > 0 and meses < LIMITE_MESES:
    saldo = saldo * (1 + JUROS) - pagamento
    meses += 1

if saldo > 0:
    print(f"Depois de {meses} meses: R$ {saldo:.2f}")
    print("O pagamento não cobre nem os juros.")
else:
    print(f"Dívida quitada em {meses} meses")