saldo = 1000.00
pagamento = 150.00
JUROS = 0.08
meses = 0

while saldo > 0:
    saldo = saldo * (1 + JUROS) - pagamento
    meses += 1

print(f"Dívida quitada em {meses} meses")


senha_correta = False
tentativa = 0

print()
while not senha_correta and tentativa < 3:
    tentativa += 1
    print(f"Verificando senha: tentativa {tentativa}")
    
print()
print()

pago = False
tentativas = 0
LIMITE_TENTATIVAS = 3
while not pago and tentativa < LIMITE_TENTATIVAS:
    tentativas += 1
    print(f"Tentativa {tentativas}: cartão recusado")
    
if not pago:
    print("Cobrança suspeita: avisar ao cliente")