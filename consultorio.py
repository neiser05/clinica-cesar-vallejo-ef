class Consultorio:
    def __init__(self, codigo, nombre, ubicacion, estado, especialidad):
        self.__codigo = int(codigo)
        self.__nombre = nombre
        self.__ubicacion = ubicacion
        self.__estado = estado
        self.__especialidad = especialidad

    def obtenerCodigo(self): return self.__codigo
    def obtenerNombre(self): return self.__nombre
    def obtenerUbicacion(self): return self.__ubicacion
    def obtenerEstado(self): return self.__estado
    def obtenerEspecialidad(self): return self.__especialidad
    def actualizarEstado(self, estado): self.__estado = estado
