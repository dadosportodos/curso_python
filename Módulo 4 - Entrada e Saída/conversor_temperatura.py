nome = input("Seu nome: ")
temperatura_c = float(input("Temperatura em ºC: "))

conversao_para_f = temperatura_c * 9 / 5 + 32

print(f"{nome}, {temperatura_c:.1f}ºC são {conversao_para_f:.1f}ºF")
print(f"{temperatura_c:.1f}", f"{conversao_para_f:.1f}", sep=" | ")
print(f"{temperatura_c:.1f} | {conversao_para_f:.1f}")