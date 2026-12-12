def pedir_datos_mascota():
    nombre = input("Nombre de la mascota: ").strip()
    especie = input("Especie: ").strip()
    edad = int(input("Edad (en años): "))
    return nombre, especie, edad

def mostrar_mascota(nombre, especie, edad):
    print("\n=== Datos de la mascota ===")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")
    print("===========================\n")

def ejecutar():
    nombre, especie, edad = pedir_datos_mascota()
    mostrar_mascota(nombre, especie, edad)

ejecutar()
