"""
Objetivos:
- Entender a diferença entre print() e return.
- Devolver resultados de uma função.
- Armazenar e reutilizar valores retornados.
- Usar retornos em expressões e em outras funções.
- Entender retornos condicionais e retornos antecipados.
"""

# 4.1 — PRINT() MOSTRA; RETURN DEVOLVE
def somar_com_print(a, b):
    resultado = a + b
    print(resultado)

# somar_com_print(10, 5)

def somar_com_return(a, b):
    resultado = a + b
    return resultado

resultado = somar_com_return(10, 5)
print(resultado)

# print() exibe uma informação no terminal.
# return devolve um valor para o código que chamou a função.

# A função somar_com_print() não devolve o resultado da soma.
# A função somar_com_return() devolve 15.
#
# Uma função pode usar print() e return, mas eles têm
# responsabilidades diferentes.

# 4.2 — ARMAZENANDO O VALOR RETORNADO
def calcular_total(preco, quantidade):
    """Calcula e devolve o valor total de uma compra"""
    total = preco * quantidade
    return total

valor_compra = calcular_total(49.90, 3)
print("\nVALOR DA COMPRA:")
print(f"R$ {valor_compra:.2f}")

# 4.3 — UTILIZANDO O RETORNO EM OUTRA OPERAÇÃO
def calcular_desconto(valor, percentual):
    """Calcula e devolve o valor do desconto"""
    desconto = valor * (percentual / 100)
    return desconto

valor_compra2 = calcular_total(200, 2)
desconto = calcular_desconto(valor_compra2, 10)
valor_final = valor_compra2 - desconto

print("\nRESUMO DA COMPRA:")
print(f"Valor original: R$ {valor_compra2:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
print(f"Valor final: R$ {valor_final:.2f}")


# 4.4 — UTILIZANDO O RETORNO DIRETAMENTE
def calcular_media(nota1, nota2):
    """Calcula e devolve a média de duas notas"""
    return (nota1 + nota2) / 2

print("\nMÉDIA DO ALUNO:")
print(calcular_media(8, 9))

media_final = calcular_media(7, 9) + 1
print(f"Média com ponto extra: {media_final}")

# 4.5 — RETURN PODE DEVOLVER DIFERENTES TIPOS DE DADOS
def obter_nome_usuario():
    """Devolve o nome de um usuário"""
    return "Luiza"

def obter_dados_produto():
    """Devolve os dados de um porduto em um dicionário"""
    produto = {
        "nome": "Teclado",
        "preco": 150.00,
        "estoque": 12
    }
    return produto

def verificar_aprovacao(media):
    """Devolve True se a média for suficiente para aprovação"""
    return media >= 7

nome = obter_nome_usuario()
produto = obter_dados_produto()
aprovado = verificar_aprovacao(8.5)

print("\nDIFERENTES TIPOS DE RETORNO:")
print(f"Nome: {nome}")
print(f"Aprovado: {aprovado}")
print(f"Produto: {produto}")

# 4.6 — RETURN ENCERRA A EXECUÇÃO DA FUNÇÃO
def verificar_idade(idade):
    """Verifica se a pessoa tem idade para entrar"""
    if idade < 18:
        return "Entrada não permitida"
    return "Entrada permitida"

print("\nVERIFICAÇÃO DE IDADE:")
print(verificar_idade(15))
print(verificar_idade(22))

def exemplo_encerramento():
    """Demonstra que o return encerra a função."""
    print("Primeira mensagem")
    return
    print("Esta mensagem nunca será exibida")

print("\nENCERRAMENTO DA FUNÇÃO:")
exemplo_encerramento()


# 4.7 — RETORNO CONDICIONAL
def calcular_frete(valor_compra):
    """
    Devolve o valor do frete conforme o valor da compra
    
    Compras a partir de R$150,00 têm frete grátis
    """
    if valor_compra >= 150:
        return 0
    return 15.90

frete_1 = calcular_frete(200)
frete_2 = calcular_frete(100)

print("\nCÁLCULO DE FRETE:")
print(f"Frete da primeira compra: R$ {frete_1:.2f}")
print(f"Frete da segunda compra: R$ {frete_2:.2f}")

# 4.8 — FUNÇÃO SEM RETURN EXPLÍCITO
def exibir_mensagem():
    """Exibe uma mensagem, mas não devolve um valor."""
    print("Bem-vindo ao sistema!")


resultado = exibir_mensagem()

print(f"Retorno da função: {resultado}")

# 4.9 — EXEMPLO REUNINDO OS CONCEITOS
def calcular_preco_final(*, preco, quantidade, desconto_percentual=0):
    """
    Calcula o preço final de uma compra
    
    Params:
        preco: preço unitário
        quantidade: quantidade de itens
        desconto_percentual: o valor do desconto
        
    Return:
        O total da minha compra
    """
    
    subtotal = preco * quantidade
    desconto = subtotal * (desconto_percentual / 100)
    total = subtotal - desconto
    
    return total

compra_1 = calcular_preco_final(preco=50, quantidade=3)
compra_2 = calcular_preco_final(preco=50, quantidade=3, desconto_percentual=10)

print("\nPREÇO FINAL:")
print(f"Compra 1: R$ {compra_1:.2f}")
print(f"Compra 2: R$ {compra_2:.2f}")