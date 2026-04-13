a = int(input())
b = int(input())

multiplos = a % b == 0
match multiplos:
    case True: print("São multíplos")
    case False: print("Não são múltiplos")