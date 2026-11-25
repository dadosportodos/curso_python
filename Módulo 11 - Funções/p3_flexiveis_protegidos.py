"""
Objetivos:
- Receber uma quantidade variável de argumentos com *args.
- Receber argumentos nomeados variáveis com **kwargs.
- Restringir parâmetros a chamadas posicionais usando /.
- Restringir parâmetros a chamadas nomeadas usando *.
- Evitar o problema de valores padrão mutáveis.
"""

# 3.1 — *ARGS: QUANTIDADE VARIÁVEL DE ARGUMENTOS POSICIONAIS
def avisar_equipe(mensagem, *pessoas):
    """
    Exibe uma mensagem para cada pessoa informada.

    Os argumentos posicionais excedentes são agrupados
    em uma tupla chamada pessoas.
    """
    if not pessoas:
        print(f"Ninguém para avisar: {mensagem}")
        return

    for pessoa in pessoas:
        print(f"@{pessoa}: {mensagem}")


avisar_equipe("Estoque acabou", "Ana", "Bruno", "Luiza", "Cecília", "Matheus")
avisar_equipe("Deploy concluído")


# 3.2 — **KWARGS: QUANTIDADE VARIÁVEL DE ARGUMENTOS NOMEADOS
def cadastrar_produto(nome, preco, **atributos):
    """
    Exibe os dados principais e os atributos de um produto.

    Os argumentos nomeados excedentes são agrupados
    em um dicionário chamado atributos.
    """
    print(f"\n{nome} (R$ {preco:.2f})")

    for chave, valor in atributos.items():
        print(f"  {chave}: {valor}")


cadastrar_produto(
    "Camiseta",
    79.90,
    tamanho="M",
    cor="preta",
    desconto=True
)

cadastrar_produto(
    "Air fryer",
    399.00,
    voltagem="220V",
    capacidade="4L"
)




# 3.3 — SOMENTE POSICIONAIS: /
def formatar_moeda(valor, /, simbolo="R$"):
    """
    Formata um valor monetário.

    O parâmetro valor só pode ser informado por posição.
    O parâmetro simbolo pode ser posicional ou nomeado.
    """
    print(f"{simbolo} {valor:.2f}")

print()
formatar_moeda(1250.50)
formatar_moeda(99.90, simbolo="US$")
# formatar_moeda(valor=100, simbolo="US$")



# 3.4 — SOMENTE NOMEADOS: *
def transferir(valor, *, de, para):
    """
    Simula uma transferência entre contas.

    valor pode ser posicional.
    de e para precisam ser informados pelo nome.
    """
    print(
        f"Transferindo R$ {valor:.2f} "
        f"de {de} para {para}"
    )

transferir(500, de="Luiza", para="Matheus")
# transferir(500, "empresa", "fornecedor")


# 3.5 — ORDEM COMPLETA DOS PARÂMETROS

def exemplo(a, b, /, c, d=0, *args, e, f=1, **kwargs):
    """
    Demonstra a ordem possível dos tipos de parâmetros.

    a e b: somente posicionais.
    c: pode ser posicional ou nomeado.
    d: pode ser posicional ou nomeado e tem valor padrão.
    args: recebe posicionais excedentes.
    e e f: somente nomeados.
    kwargs: recebe nomeados excedentes.
    """

    print("a:", a)
    print("b:", b)
    print("c:", c)
    print("d:", d)
    print("args:", args)
    print("e:", e)
    print("f:", f)
    print("kwargs:", kwargs)

exemplo(1, 2, 3, 4, 5, 6, e=7, g=8)

# 3.6 — ARMADILHA: VALOR PADRÃO MUTÁVEL
# 3.7 — CORREÇÃO: USAR NONE COMO VALOR PADRÃO
def adicionar_ao_carrinho(item, carrinho=None):
    if carrinho is None:
        carrinho = []
        
    carrinho.append(item)
    print(f"Carrinho: {carrinho}")
    
adicionar_ao_carrinho("notebook")
adicionar_ao_carrinho("caneca")
