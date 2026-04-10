idade = 20

maior_idade = idade >= 18
print(maior_idade, type(maior_idade))

#OPERADORES LOGICOS
verifica_email = True
verifica_senha = False

login = verifica_email and verifica_senha
print(login)

if not login:
    print("Ow... seja mais inteligente! Loga ai...")

#NOTAS...

nota_final = 2

if nota_final < 4:
    print("Reprovado")
elif nota_final < 6:
    print("Recuperacao")
else:
    print("Aprovado")


print("FIM")