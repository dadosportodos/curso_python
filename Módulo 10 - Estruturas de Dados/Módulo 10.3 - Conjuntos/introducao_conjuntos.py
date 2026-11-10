"""
lista = []
tupla = ()
conjutnos = {} / set()
"""

cadastro = ["PE", "SP", "PE", "RJ", "SP", "PE"]
estados = set(cadastro)
print(cadastro)
print(sorted(estados))

print(len(estados))
print("PE" in estados)


newsletter = {"ana@email.com", "bruno@email.com"}
newsletter.add("carla@email.com")
newsletter.add("ana@email.com")

print(newsletter)
print(len(newsletter))

newsletter.remove("bruno@email.com")
newsletter.discard("zeca@email.com")
print(newsletter)
print(sorted(newsletter))


# União, interseção e diferença

loja_fisica = {"ana", "bruno", "carla", "diego"}
loja_online = {"carla", "diego", "eva", "fabio"}

# União: todos os clientes dos dois canais
print(sorted(loja_fisica | loja_online))

# Interseção: clientes que compraram nos dois canais
print(sorted(loja_fisica & loja_online))

# Diferença: clientes exclusivos da loja online
print(sorted(loja_online - loja_fisica))

# Diferença: clientes exclusivos da loja física
print(sorted(loja_fisica - loja_online))

# A Diferença simétrica
ids_ontem = {101, 102, 103, 104}
ids_hoje = {102, 103, 104, 105, 106}

# Elementos que estão em apenas um dos conjuntos
print(sorted(ids_ontem ^ ids_hoje))

# Elementos que saíram
print(sorted(ids_ontem - ids_hoje))

# Elementos que entraram
print(sorted(ids_hoje - ids_ontem))

# Subconjunto e Superconjunto
NECESSARIAS = {"ler", "editar"}

permissoes_ana = {"ler", "editar", "publicar"}
permissoes_bruno = {"ler"}

# Verifica se todas as permissões necessárias estão disponíveis
print(NECESSARIAS <= permissoes_ana)
print(NECESSARIAS <= permissoes_bruno)

# Usando o método issubset()
print(NECESSARIAS.issubset(permissoes_ana))
print(NECESSARIAS.issubset(permissoes_bruno))

# Verifica se Ana possui todas as permissões necessárias
print(permissoes_ana >= NECESSARIAS)

# Mostra o que falta para Bruno
print(sorted(NECESSARIAS - permissoes_bruno))