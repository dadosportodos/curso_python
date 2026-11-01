# nota = 7.5

# if nota >= 7:
#     print("Aprovado")
# elif nota >= 5:
#     print("Recuperação")
# else:
#     print("Reprovado")
    
    
venda = 7000

if venda >= 10000:
    taxa = 0.08
elif venda >= 5000:
    taxa = 0.05
else:
    taxa = 0.03
    
print(f"Comissão calculada: R${venda * taxa:.2f}")