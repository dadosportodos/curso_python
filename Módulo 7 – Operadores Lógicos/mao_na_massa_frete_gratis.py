"""
O PROGRAMA DEVE
1- Perguntar o valor da compra.
2- Perguntar se é cliente VIP (s/n).
3- Perguntar se a região é atendida (s/n).
4- Mostrar True ou False para o frete grátis.

REGRA: Região atendida E ( compra ≥ 200 OU (VIP com compra ≥ 100) )
"""

# Entrada
valor = float(input("Valor da compra: R$ "))
vip = input("É cliente VIP (s/n): ").lower() == "s" # Comparação Direita com atribuição
regiao_atendida = input("A região é atendida (s/n): ").lower() == "s"

# Processamento
compra_grande = valor >= 200
vip_com_compra_media = vip and valor >= 100
frete_gratis = regiao_atendida and (compra_grande or vip_com_compra_media)

# Saída
print(f"Frete Grátis?: {frete_gratis}")