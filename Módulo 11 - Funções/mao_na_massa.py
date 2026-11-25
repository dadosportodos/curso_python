"""
EXERCÍCIO — RESUMO DO VENDEDOR

Enunciado:
Crie uma função chamada resumo_vendedor() com a assinatura:

    resumo_vendedor(nome, *vendas, meta=1000, taxa=0.05)

A função deve:
1. Ter uma docstring.
2. Se não houver vendas, exibir "nenhuma venda hoje".
3. Se houver vendas:
   - calcular o total vendido;
   - informar a quantidade de vendas;
   - calcular a comissão;
   - informar se bateu a meta ou quanto falta.

A solução está implementada abaixo.
"""

def resumo_vendedor(nome, *vendas, meta=1000, taxa=0.05):
    """
    Calcula o total vendido, a comissão e verifica se o vendedor
    atingiu a meta estabelecida.
    """

    # 3. Verificar se o vendedor realizou alguma venda.
    if not vendas:
        print(f"{nome}: nenhuma venda hoje")
        return
    
    
    # 4. Calcular as informações:
    # - Total vendido usando sum().
    total = sum(vendas)
    # - Quantidade de vendas usando len().
    quantidade = len(vendas)
    # - Comissão multiplicando o total pela taxa.
    comissao = total * taxa
    
    
    # 5. Verificar se o vendedor atingiu a meta.
    if total >= meta:
        situacao = "Bateu a meta"
    else:
        faltam = meta - total
        situacao = f"Faltam R${faltam:.2f}"
    
    
    # 6. Exibir o resumo:
    print(
        f"{nome}: R$ {total:.2f} em {quantidade} venda(s), "
        f"comissão R$ {comissao:.2f} - {situacao}"
    )
    
resumo_vendedor("Ana", 450, 320, 610)
resumo_vendedor("Bruno", 200, meta=500)
resumo_vendedor("Carla")
resumo_vendedor("Diego", 900, 400, taxa=0.08)