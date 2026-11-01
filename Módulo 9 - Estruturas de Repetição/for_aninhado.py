# FOR ANINHADO
# O laço interno executa todas as suas voltas para cada volta do laço externo
for dia in range(1, 4):
    print(f"\nDia {dia}")
    
    for turno in range(1, 3):
        print(f"   Verificando turno {turno}")
        
# 3 voltas do laço externo x 2 voltas do laço interno = 6 execuções do print interno


for numero in range(1, 11):
    print(f"\nTabuado do número {numero}")
    
    for multiplicador in range(1, 11):
        resultado = numero * multiplicador
        print(f"{numero} x {multiplicador} = {resultado}")