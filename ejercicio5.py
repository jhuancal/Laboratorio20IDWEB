estudiantes = []

def agregar():
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    promedio = float(input("Promedio: "))
    estudiante = {"nombre": nombre, "edad": edad, "promedio": promedio}
    estudiantes.append(estudiante)

def mostrar():
    for e in estudiantes:
        print(e)

def mejor_promedio():
    if estudiantes:
        mejor = max(estudiantes, key=lambda x: x["promedio"])
        print("Mejor estudiante:", mejor)
    else:
        print("No hay estudiantes registrados.")

def buscar():
    nombre = input("Nombre a buscar: ")
    for e in estudiantes:
        if e["nombre"] == nombre:
            print("Encontrado:", e)
            return
    print("No encontrado.")

def eliminar():
    nombre = input("Nombre a eliminar: ")
    for e in estudiantes:
        if e["nombre"] == nombre:
            estudiantes.remove(e)
            print("Eliminado.")
            return
    print("No encontrado.")

while True:
    print("\nMenu:")
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Mostrar estudiante con mejor promedio")
    print("4. Buscar por nombre")
    print("5. Eliminar por nombre")
    print("6. Salir")

    opcion = input("Opcion: ")

    if opcion == "1":
        agregar()
    elif opcion == "2":
        mostrar()
    elif opcion == "3":
        mejor_promedio()
    elif opcion == "4":
        buscar()
    elif opcion == "5":
        eliminar()
    elif opcion == "6":
        break
    else:
        print("Opcion invalida.")



