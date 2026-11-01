"""
Objetivo: criar um programa que classifica chamados de suporte de acordo com sua prioridade.

Dados iniciais:
- Mensagem do chamado.
- Plano do cliente.
- Horas desde a abertura.
- Status do sistema.

Planos: OURO, BORNZE, PRATA

Instruções:
1. Verificar se a mensagem está vazia. Se estiver, solicitar mais detalhes.
2. Inicializar a prioridade como BAIXA.
3. Se o chamado estiver aberto há 8 horas ou mais, alterar para MÉDIA.
4. Se estiver aberto há 24 horas ou mais, alterar para ALTA.
5. Se o cliente tiver plano ouro e estiver esperando há pelo menos 4 horas, alterar para ALTA.
6. Se o sistema estiver fora do ar, alterar para URGENTE.
7. Exibir a prioridade final do chamado.

Restrição: resolver o desafio utilizando if independentes, sem utilizar elif.
"""

mensagem = "Não consigo acessar a aula 9"
plano = "bronze"
horas_aberto = 30
sistema_fora = True 

if not mensagem:
    print("Chamado sem descrição: pedir mais detalhes")
else:
    prioridade = "BAIXA"
    
    if horas_aberto >= 8:
        prioridade = "MÉDIA"
        
    if horas_aberto >= 24:
        prioridade = "ALTA"
    
    if plano == "ouro" and horas_aberto >= 4:
        prioridade = "ALTA"
        
    if sistema_fora:
        prioridade = "URGENTE"
        
    print(f"Prioridade: {prioridade}")