def normalizar(lista, modo):
    if modo == "minmax":
        minimo, maximo = min(lista), max(lista)
        rango = maximo - minimo
        if rango == 0:
            return [0 for _ in lista]
        return [(x - minimo) / rango for x in lista]

    elif modo == "zscore":
        media = sum(lista) / len(lista)
        varianza = sum((x - media)**2 for x in lista) / len(lista)
        desviacion = varianza**0.5
        if desviacion == 0:
            return [0 for _ in lista]
        return [(x - media) / desviacion for x in lista]

    elif modo == "unit":
        norma = (sum(x**2 for x in lista))**0.5
        if norma == 0:
            return [0 for _ in lista]
        return [x / norma for x in lista]

    else:
        print("Modo invalido")
        return lista

valores = [10, 20, 30]
print("MinMax:", normalizar(valores, "minmax"))
print("ZScore:", normalizar(valores, "zscore"))
print("Unit:", normalizar(valores, "unit"))


# import numpy as np

# def normalizar_np(lista, modo):
#     arr = np.array(lista, dtype=float)

#     if modo == "minmax":
#         minimo, maximo = arr.min(), arr.max()
#         rango = maximo - minimo
#         return (arr - minimo) / rango if rango != 0 else np.zeros_like(arr)

#     elif modo == "zscore":
#         media, desviacion = arr.mean(), arr.std()
#         return (arr - media) / desviacion if desviacion != 0 else np.zeros_like(arr)

#     elif modo == "unit":
#         norma = np.linalg.norm(arr)
#         return arr / norma if norma != 0 else np.zeros_like(arr)

#     else:
#         print("Modo inválido")
#         return arr

# valores = [10, 20, 30]
# print("MinMax:", normalizar_np(valores, "minmax"))
# print("ZScore:", normalizar_np(valores, "zscore"))
# print("Unit:", normalizar_np(valores, "unit"))
