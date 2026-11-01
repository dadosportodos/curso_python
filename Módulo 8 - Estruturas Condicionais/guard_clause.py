# GUARD CLAUSE
idade = 17
tem_cadastro = True

if idade >= 18:
    if tem_cadastro:
        print("Acesso permitido!")
    else:
        print("Você precisa ter cadastro.")
else:
    print("Você precisa ser maior de idade.")
    
    
    
if idade < 18:
    print("Você precisa ser maior de idade")
    
elif not tem_cadastro:
    print("Você precisa ter cadastro")
    
else:
    print("Acesso permitido")