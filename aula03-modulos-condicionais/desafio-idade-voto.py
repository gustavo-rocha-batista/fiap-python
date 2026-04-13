idade = int(input("Qual sua idade? "))

def verificar_idade(idade):
    if idade >= 18 and idade < 70:
        print("Voto é obrigatório!")
    elif idade >= 70 or idade >= 16:
        print("Voto é facultativo!")
    else:
        print("Não pode votar!")

verificar_idade(idade)