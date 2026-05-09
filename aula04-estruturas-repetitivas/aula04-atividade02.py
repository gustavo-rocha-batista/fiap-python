def validar_nota(nota):
    while nota < 0 or nota > 10:
        nota = float(input('Nota inválida, tem que ser de 0 a 10: '))
    return nota

nota1 = float(input('Digite a primeira nota: '))
validar_nota(nota1)
nota2 = float(input('Digite a segunda nota: '))
validar_nota(nota2)

media = (nota1 + nota2) / 2
print(media)