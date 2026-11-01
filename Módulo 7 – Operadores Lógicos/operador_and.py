tem_inscrito_no_campeonato = False
tem_documento = False
# print(tem_inscrito_no_campeonato and tem_documento)

# OR
tem_ingresso_promocional = False
eh_socio = False
# print(tem_ingresso_promocional or eh_socio)

suspenso = False
#print(not suspenso)

valor = 90
eh_vip = True

frete_gratis = valor >= 250 or (eh_vip and valor >= 100)
# print(frete_gratis)

idade = 14
comparaccao = idade >= 13 and idade <= 17

False and print("não aparece")
True and print("aparece")
True or print("não aparece")
False or print("aparece")

resultado = True and print("Olá")
print(resultado)