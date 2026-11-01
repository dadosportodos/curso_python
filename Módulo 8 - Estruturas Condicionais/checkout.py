"""
Objetivo: criar um programa que simula a finalização de uma compra.

Instruções:
1. Criar as variáveis com os dados da compra: subtotal, estado, CEP, cupom e status de cliente premium.
2. Verificar se o carrinho está vazio.
3. Verificar se o CEP foi informado.
4. Verificar se o cupom é válido. Se não for, exibir um aviso.
5. Definir o valor do frete de acordo com o estado usando match-case.
6. Verificar as condições para conceder frete grátis:
   - Subtotal igual ou superior a R$ 200.
   - Cliente premium.
   - Cupom FRETEGRATIS.
7. Calcular o valor total da compra.
8. Exibir o resumo somente se as validações permitirem finalizar a compra.
9. Informar quanto falta para conseguir frete grátis quando aplicável.

Subtotal	Mensagem
R$ 100	Não mostra aviso
R$ 150	Faltam R$ 50
R$ 180	Faltam R$ 20
R$ 199	Faltam R$ 1
R$ 200	Frete grátis
"""


# Dados da compra
subtotal = 189.90
estado = "PE"
cep = ""
cupom = "FRETE10"
cliente_premium = False 

# Checkout

# 1. Validação dos dados
pode_finalizar = True
if subtotal <= 0:
    print("Seu carrinho está vazio.")
    pode_finalizar = False
    
if not cep:
    print("Informe o CEP de entrega")
    pode_finalizar = False
    
# Cupom válido = FRETEGRATIS
if cupom and cupom != "FRETEGRATIS":
    print(f"Aviso: o cupom {cupom} não existe")
    
# 2. Cálculo de frete por estado
match estado:
    case "SP":
        frete = 12.90
    case "RJ" | "MG" | "ES":
        frete = 18.90
    case _:
        frete = 29.90
        
# 3. Regras para o Frete Gratis
if subtotal >= 200:
    frete = 0

if cliente_premium:
    frete = 0
    
if cupom == "FRETEGRATIS":
    frete = 0


# 4. Resumo
if pode_finalizar:
    total = subtotal + frete
    
    print("\n--- RESUMO DA COMPRA ---")
    print(f"Subtotal: R$ {subtotal:.2f}")
    print(f"Frete: R$ {frete:.2f}")
    
    if frete > 0 and subtotal >= 150:
        faltam = 200 - subtotal
        print(f"Faltam R$ {faltam:.2f} para o frete grátis")
        
    print(f"Total: R${total:.2f}")
else:
    print("\nNão foi possível finalizar a compra.")
    
print("=" * 32)