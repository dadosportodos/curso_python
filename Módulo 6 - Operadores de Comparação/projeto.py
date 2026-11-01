# Validador de Senha
# Pedi pro usuário digitar uma senha
# Pedi pra ele digitar a senha novamente
# Verificar se a senha tem 8 caracteres ou mais
# Verificar se ela é diferente de "12345678"
# Verificar se a confirmação corresponde à senha que ele mandou primeiro
# Exibi True ou False para cada verificação

# Entrada
senha = input("Digite sua senha: ")
confirmacao = input("Repita sua senha: ")

# Processamento
tamanho_ok = len(senha) >= 8
nao_e_obvia = senha != "12345678"
confere = senha == confirmacao

# Saída
print("RESULTADO")
print(f"8 caracteres ou mais?: {tamanho_ok}")
print(f"É diferente de '12345678': {nao_e_obvia}")
print(f"Confirmação confere?: {confere}")