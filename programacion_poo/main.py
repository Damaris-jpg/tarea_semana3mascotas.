from mascota import Mascota


def main():
    # Creamos dos objetos de la clase Mascota como solicita la guía
    mascota1 = Mascota("Luna", "Perra", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    # Mostramos la información y el sonido de cada mascota
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


if __name__ == "__main__":
    main()
