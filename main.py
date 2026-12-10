# Importamos la clase Mascota desde mascota.py
from mascota import Mascota

# Creamos dos objetos de la clase Mascota
mascota1 = Mascota("Toby", "Perro", 4)
mascota2 = Mascota("Michi", "Gato", 2)

# Mostramos información y ejecutamos métodos
print("--- Mascota 1 ---")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print("\n--- Mascota 2 ---")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()