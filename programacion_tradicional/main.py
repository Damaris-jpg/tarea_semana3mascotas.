# Programación tradicional: uso de variables y funciones sin clases ni objetos


def registrar_mascota():
  nombre = input("Ingrese el nombre de la mascota: ").strip()
  especie = input("Ingrese la especie (perro, gato, ave, etc.): ").strip()
  edad = int(input("Ingrese la edad en años: "))
  return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
  print("\n=== Información de la mascota (Tradicional) ===")
  print(f"Nombre: {nombre}")
  print(f"Especie: {especie}")
  print(f"Edad: {edad} años")
  print("================================================")


def hacer_sonido(nombre, especie):
  esp = especie.lower()
  if esp in ("perro", "perra"):
    print(f"{nombre} dice: ¡Guau, guau!")
  elif esp in ("gato", "gata"):
    print(f"{nombre} dice: ¡Miau!")
  elif esp in ("ave", "pájaro", "pajaro", "loro"):
    print(f"{nombre} dice: ¡Pío, pío!")
  else:
    print(f"{nombre} ({especie}) hace un sonido.")


def main():
  nombre, especie, edad = registrar_mascota()
  mostrar_informacion(nombre, especie, edad)
  hacer_sonido(nombre, especie)


if __name__ == "__main__":
  main()