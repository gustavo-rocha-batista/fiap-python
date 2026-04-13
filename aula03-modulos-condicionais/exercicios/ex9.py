cod_estado = int(input("Insira o código de estado: "))
peso = float(input("Insira o peso da carga do caminhão (toneladas): "))
cod_carga = int(input("Insira o código da carga (10-40):"))
preco_carga = 0.0
aliquota = 0.0

peso *= 1000

match cod_estado:
    case 1:
        aliquota = 35
    case 2:
        aliquota = 25
    case 3:
        aliquota = 15
    case 4:
        aliquota = 5
    case 5:
        aliquota = 0

if cod_carga >= 10 and cod_carga <= 20:
    preco_carga = peso*100.00
elif cod_carga > 20 and cod_carga <= 30:
    preco_carga = peso*250.00
elif cod_carga > 30 and cod_carga <= 40:
    preco_carga = peso*340.00

imposto_cobrado = preco_carga * (aliquota/100)
total_cobrado = preco_carga + imposto_cobrado

print(f"Peso da carga em kg: {peso}")
print(f"Preço da carga do caminhão (antes dos impostos): {preco_carga}")
print(f"Valor imposto: {imposto_cobrado}")
print(f"Valor total (carga + impostos): {total_cobrado}")
