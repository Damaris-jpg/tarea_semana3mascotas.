from mascota import Mascota


def main():
  # Creamos dos objetos de la clase Mascota como solicita la guía
  mascota1 = Mascota("Luna", "Perra", 3)
  mascota2 = Mascota("Michi", "Gato", 2)

  # Mostramos la información de cada mascota
  mascota1.mostrar_informacion()
  mascota2.mostrar_informacion()


if __name__ == "__main__":
  main()