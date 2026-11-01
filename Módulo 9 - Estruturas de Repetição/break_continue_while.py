tentativas = 0

while tentativas < 3:
    tentativas += 1
    aprovado = tentativas == 2  # simulação de aprovação na 2ª tentativa

    if aprovado:
        print(f"Aprovado na tentativa {tentativas}")
        break

    print(f"Tentativa {tentativas}: recusado")
