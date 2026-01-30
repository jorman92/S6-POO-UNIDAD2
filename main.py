"""
============================================
PROGRAMA PRINCIPAL - Sistema de Vehículos
============================================
Autor: Yorman Hurtado
Asignatura: Programacion Orientada a objetos

Este programa demuestra los conceptos de POO:
- HERENCIA: Auto y Moto heredan de Vehiculo
- ENCAPSULACIÓN: Atributos privados con getters/setters
- POLIMORFISMO: Métodos sobrescritos en clases derivadas
"""

# Importamos las clases desde los módulos
from modelos import Vehiculo, Auto, Moto
from servicios.garage import Garage


def main():
    """Función principal del programa"""

    print("=" * 50)
    print("   DEMOSTRACIÓN DE POO EN PYTHON")
    print("=" * 50)

    # ==========================================
    # 1. CREACIÓN DE INSTANCIAS
    # ==========================================
    print("\n--- Creando instancias de vehículos ---")

    # Instancia de la clase base
    vehiculo_generico = Vehiculo("Genérico", "Básico", 2020)

    # Instancias de clases derivadas (HERENCIA)
    auto1 = Auto("Toyota", "Corolla", 2023, 4)
    auto2 = Auto("Honda", "Civic", 2022, 4)
    moto1 = Moto("Yamaha", "R15", 2023, 155)
    moto2 = Moto("Honda", "CBR", 2021, 600)

    print("Vehículos creados exitosamente!")

    # ==========================================
    # 2. DEMOSTRACIÓN DE ENCAPSULACIÓN
    # ==========================================
    print("\n--- Demostración de ENCAPSULACIÓN ---")

    # Accedemos a atributos privados mediante getters
    print(f"Marca del auto1 (getter): {auto1.get_marca()}")
    print(f"Modelo del auto1 (getter): {auto1.get_modelo()}")

    # Modificamos usando setters
    auto1.set_marca("Toyota Motor")
    print(f"Marca modificada (setter): {auto1.get_marca()}")

    # ==========================================
    # 3. DEMOSTRACIÓN DE POLIMORFISMO
    # ==========================================
    print("\n--- Demostración de POLIMORFISMO ---")

    # Mismo método describir(), diferente resultado
    print(f"Vehículo genérico: {vehiculo_generico.describir()}")
    print(f"Auto: {auto1.describir()}")
    print(f"Moto: {moto1.describir()}")

    # Mismo método acelerar(), diferente comportamiento
    print(f"\n{vehiculo_generico.acelerar()}")
    print(f"{auto1.acelerar()}")
    print(f"{moto1.acelerar()}")

    # ==========================================
    # 4. USO DEL SERVICIO GARAGE
    # ==========================================
    print("\n--- Uso del servicio Garage ---")

    # Creamos un garage
    mi_garage = Garage("Mi Garage Personal")

    # Agregamos vehículos
    mi_garage.agregar_vehiculo(auto1)
    mi_garage.agregar_vehiculo(auto2)
    mi_garage.agregar_vehiculo(moto1)
    mi_garage.agregar_vehiculo(moto2)

    # Listamos vehículos (polimorfismo en acción)
    mi_garage.listar_vehiculos()

    # Probamos aceleración (polimorfismo en acción)
    mi_garage.probar_vehiculos()

    # ==========================================
    # 5. MÉTODOS ESPECÍFICOS DE CADA CLASE
    # ==========================================
    print("\n--- Métodos específicos de cada clase ---")
    print(f"Auto: {auto1.abrir_maletero()}")
    print(f"Moto: {moto1.hacer_caballito()}")

    # ==========================================
    # RESUMEN FINAL
    # ==========================================
    print("\n" + "=" * 50)
    print(f"Total de vehículos en garage: {mi_garage.contar_vehiculos()}")
    print("Programa finalizado exitosamente!")
    print("=" * 50)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
