# PROJETO: COMPARAR DUAS SEMANAS DE VENDAS

vendas = [
    1200, 980, 1430, 1100, 2050, 2600, 1900,
    1350, 1010, 1500, 1280, 2210, 2890, 2300
]

DIAS = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]

# 1. Validar: precisamos ter exatamente 14 dias
if len(vendas) != 14:
    print(f"A planilha de vendas tem {len(vendas)} dias. Esperado é 14")
else:

    # 2. Fatiar (slicing): Separar as duas semanas
    semana_passada = vendas[:7]
    esta_semana = vendas[7:]
    
    # 3. Calcular: totais e variação percentual
    total_passada = sum(semana_passada)
    total_esta = sum(esta_semana)
    
    variacao = (total_esta - total_passada) / total_passada * 100
    
    # 4. Identiifcar: melhor dia e top 3
    melhor_valor = max(esta_semana)
    indice_melhor_dia = esta_semana.index(melhor_valor)
    melhor_dia = DIAS[indice_melhor_dia]
    
    top3 = sorted(esta_semana, reverse=True)[:3]
    
    # 5. Mostrar resumo
    print(f"Semana passada: R$ {total_passada:.2f}")
    print(f"Esta semana: R$ {total_esta:.2f}")
    print(f"Variação: {variacao:+.1f}%")
    print(f"Melhor dia: {melhor_dia} (R$ {melhor_valor:.2f})")
    print(f"Top 3 dias: {top3}")
    
    