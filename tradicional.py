# Programación Tradicional
def registrar_mascota():
    nombre = input("Nombre de la mascota: ")
    especie = input("Especie (perro, gato, etc.): ")
    edad = input("Edad: ")
    return nombre, especie, edad

def mostrar_mascota(nombre, especie, edad):
    print("\n--- Datos de la mascota ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad)
nombre_m, especie_m, edad_m = registrar_mascota()
mostrar_mascota(nombre_m, especie_m, edad_m)