salario_base = float(input("Ingrese salario base: "))
horas_extras = int(input("Ingrese horas extras: "))
pago_hora_extra = float(input("Pago por hora extra: "))
bono = float(input("Ingrese bono: "))
afp = float(input("Porcentaje AFP: "))
salud = float(input("Porcentaje Salud: "))

salario_bruto = salario_base + (horas_extras * pago_hora_extra) + bono
descuentos = (salario_base * afp / 100) + (salario_base * salud / 100)
salario_neto = salario_bruto - descuentos

print("Salario Bruto:", salario_bruto)
print("Descuentos Totales:", descuentos)
print("Salario Neto:", salario_neto)
