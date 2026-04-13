salario = float(input())
ajuste = 0.0
salario_antes = salario
if salario <= 280:
    ajuste = 1.2
    salario *= ajuste
elif salario > 280 and salario <= 700:
    ajuste = 1.15
    salario *= ajuste
elif salario > 700 and salario <= 1500:
    ajuste = 1.10
    salario *= ajuste
else:
    ajuste = 1.05
    salario *= ajuste

print(f"Salário antes do reajuste: R$ {salario_antes:.2f}")
print(f"Percentual do reajuste: {(ajuste-1)*100:.2f}%")
print(f"Valor aumento: R$ {salario-salario_antes:.2f}")
print(f"Novo salário: R$ {salario:.2f}")