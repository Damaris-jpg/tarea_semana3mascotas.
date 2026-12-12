class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("\n=== Información de la mascota (POO) ===")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")
        print("=======================================\n")

    def cumplir_anios(self):
        self.edad += 1
        print(f"¡Feliz cumpleaños, {self.nombre}! Ahora tiene {self.edad} años.")

    def hacer_sonido(self):
        esp = self.especie.strip().lower()
        if esp in ("perro", "perra"):
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif esp in ("gato", "gata"):
            print(f"{self.nombre} dice: ¡Miau!")
        elif esp in ("ave", "pájaro", "pajaro", "loro"):
            print(f"{self.nombre} dice: ¡Pío, pío!")
        else:
            print(f"{self.nombre} ({self.especie}) hace un sonido.")
