ingreso_mensual = float(input("Ingrese su ingreso mensual: "))
ingreso_anual = ingreso_mensual * 14 

tramos = [(20000, 0.0), (50000, 0.10), (100000, 0.20), (float("inf"), 0.30)]

impuesto_total = 0
limite_inferior = 0

print("Calculo de impuestos en Tramos:")

for limite_superior, tasa in tramos:
    if ingreso_anual > limite_inferior:
        monto_tramo = min(ingreso_anual, limite_superior) - limite_inferior
        impuesto_tramo = monto_tramo * tasa
        impuesto_total += impuesto_tramo
        print(f"Tramo {limite_inferior}-{limite_superior}: {impuesto_tramo}")
    limite_inferior = limite_superior

tasa_efectiva = (impuesto_total / ingreso_anual) * 100

print("Total impuesto:", impuesto_total)
print("Tasa efectiva real:", tasa_efectiva, "%")

