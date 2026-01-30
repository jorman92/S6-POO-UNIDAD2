class Vehiculo:
    def __init__(self, marca, modelo, anio):
        self.__marca = marca
        self.__modelo = modelo
        self.anio = anio

    def get_marca(self):
        return self.__marca

    def set_marca(self, marca):
        self.__marca = marca

    def get_modelo(self):
        return self.__modelo

    def set_modelo(self, modelo):
        self.__modelo = modelo

    def describir(self):
        return f"Vehiculo: {self.__marca} {self.__modelo} ({self.anio})"

    def acelerar(self):
        return "El vehiculo esta acelerando..."


class Auto(Vehiculo):
    def __init__(self, marca, modelo, anio, num_puertas):
        super().__init__(marca, modelo, anio)
        self.num_puertas = num_puertas

    def describir(self):
        return f"Auto: {self.get_marca()} {self.get_modelo()} ({self.anio}) - {self.num_puertas} puertas"

    def acelerar(self):
        return "El auto acelera suavemente..."

    def abrir_maletero(self):
        return "Maletero abierto"


class Moto(Vehiculo):
    def __init__(self, marca, modelo, anio, cilindrada):
        super().__init__(marca, modelo, anio)
        self.cilindrada = cilindrada

    def describir(self):
        return f"Moto: {self.get_marca()} {self.get_modelo()} ({self.anio}) - {self.cilindrada}cc"

    def acelerar(self):
        return "La moto acelera rapidamente..."

    def hacer_caballito(self):
        return "La moto hace un caballito!"
