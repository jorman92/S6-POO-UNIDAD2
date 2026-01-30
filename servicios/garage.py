"""
Módulo de servicios - Garage
Contiene la lógica del sistema para gestionar vehículos.
"""

class Garage:
    """
    Clase de servicio que gestiona una colección de vehículos.
    Demuestra el uso de las clases del modelo.
    """

    def __init__(self, nombre):
        self.nombre = nombre
        self.__vehiculos = []  # Lista privada de vehículos (encapsulación)

    def agregar_vehiculo(self, vehiculo):
        """Agrega un vehículo al garage"""
        self.__vehiculos.append(vehiculo)
        print(f"Vehículo agregado al garage '{self.nombre}'")

    def listar_vehiculos(self):
        """
        Lista todos los vehículos.
        POLIMORFISMO EN ACCIÓN: Llama a describir() de cada vehículo,
        y cada uno responde según su propia implementación.
        """
        print(f"\n=== Vehículos en '{self.nombre}' ===")
        if not self.__vehiculos:
            print("No hay vehículos en el garage.")
        else:
            for i, vehiculo in enumerate(self.__vehiculos, 1):
                # Aquí se demuestra el POLIMORFISMO
                print(f"{i}. {vehiculo.describir()}")

    def probar_vehiculos(self):
        """
        Prueba la aceleración de todos los vehículos.
        POLIMORFISMO EN ACCIÓN: Cada vehículo acelera de forma diferente.
        """
        print(f"\n=== Prueba de aceleración ===")
        for vehiculo in self.__vehiculos:
            # Polimorfismo: mismo método, diferente comportamiento
            print(f"- {vehiculo.acelerar()}")

    def contar_vehiculos(self):
        """Retorna la cantidad de vehículos"""
        return len(self.__vehiculos)
