"""
Objetivos:
- Definir funções com def.
- Entender a diferença entre definir e chamar.
- Reaproveitar código.
- Escrever docstrings.
- Entender funções sem parâmetros e sem retorno
"""

# 1.1 — DEFININDO E CHAMANDO UMA FUNÇÃO
def imprimir_cabecalho():
    """Mostra o cabeçalho de um relatório de vendas."""
    print("=" * 30)
    print("RELATÓRIO DE VENDAS")
    print("=" * 30)


imprimir_cabecalho()

# 1.2 — UMA FUNÇÃO PODE SER CHAMADA VÁRIAS VEZES

def mostrar_linha_separadora():
    """Imprimir uma linha para separar informações"""
    print("-" * 30)
    

mostrar_linha_separadora()
print("Vendas do dia")
mostrar_linha_separadora()
print("Total: R$999")
mostrar_linha_separadora()
print("Fim do expediente")
mostrar_linha_separadora()




# 1.3 — REAPROVEITAMENTO: EVITANDO CÓDIGO REPETIDO
# Imagine que a chave PIX aparece em vários pontos do sistema.
CHAVE_PIX = "pagamentos@lojanova.com.br"

def imprimir_rodape_pagamento():
    """Mostra a chave PIX utilizada pela empresa"""
    print(f"Pague com PIX: {CHAVE_PIX}")

print("\nBOLETO DO MÊS DISPONÍVEL")
imprimir_rodape_pagamento()

print("\nLEMBRETE: SUA FATURA VENCE AMANHÃ")
imprimir_rodape_pagamento()

print("\nSEGUNDA VIA GERADA")
imprimir_rodape_pagamento()


# 1.4 — DOCSTRING
def registrar_backup():
    """
    Registra no log que o backup diário foi concluído.

    Neste exemplo, a função apenas simula o registro
    imprimindo uma mensagem no terminal.
    """
    print("[LOG] Backup diário concluído")


registrar_backup()
#help(print)


# 1.5 — FUNÇÃO SEM PARÂMETROS E SEM RETORNO EXPLÍCITO
def enviar_aviso_backup():
    """Simula o envio de um aviso de conclusão do backup."""
    print("Backup concluído com sucesso!")


resultado = enviar_aviso_backup()
print(f"Conteúdo da variável resultado: {resultado}")


# 1.6 — ERROS COMUNS
# Erro 1: esquecer os parênteses.
imprimir_rodape_pagamento()

# Erro 2: chamar uma função antes de sua definição ser executada.

def enviar_relatorio():
    print("Relatório enviado")
enviar_relatorio()