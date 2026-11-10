# DESAFIO: QUEM TERMINOU O CURSO?

# Lista de inscrições
inscricoes = [
    "ana@email.com",
    "bruno@email.com",
    "carla@email.com",
    "diego@email.com",
    "eva@email.com",
    "fabio@email.com",
    "ana@email.com"
]

# Alunos que assistiram à primeira aula
aula_1 = {
    "ana@email.com",
    "bruno@email.com",
    "carla@email.com",
    "diego@email.com"
}

# Alunos que assistiram à última aula
aula_final = {
    "ana@email.com",
    "carla@email.com",
    "gabi@email.com"
}


# 1. Converter as inscrições em conjunto para remover duplicatas.
inscritos = set(inscricoes)


# 2. Identificar quem assistiu às aulas, mas não está inscrito.
sem_inscricao = (aula_1 | aula_final) - inscritos

if sem_inscricao:
    print(f"Atenção, sem inscrição: {sorted(sem_inscricao)}")


# 3. Identificar os alunos que nunca começaram o curso.
nunca_comecaram = inscritos - aula_1


# 4. Identificar os alunos que começaram, mas não terminaram.
pararam = aula_1 - aula_final


# 5. Identificar os alunos que concluíram o curso.
concluiram = aula_final & inscritos


# 6. Calcular a taxa de conclusão do curso.
taxa = len(concluiram) / len(inscritos) * 100


# 7. Exibir a quantidade de inscrições e alunos únicos.
print(f"\nInscrições: {len(inscricoes)} linhas, {len(inscritos)} alunos")


# 8. Exibir os alunos que nunca começaram o curso.
print(f"Nunca começaram: {sorted(nunca_comecaram)}")


# 9. Exibir os alunos que começaram, mas não terminaram.
print(f"Pararam no meio: {sorted(pararam)}")


# 10. Exibir os alunos que concluíram o curso.
print(f"Concluíram: {sorted(concluiram)}")

# 11. Exibir a taxa de conclusão.
print(f"Conclusão: {taxa:.1f}%")