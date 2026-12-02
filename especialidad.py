
class Especialidad:
    def __init__(self, codigo, nombre):
        self.__codigo = int(codigo)
        self.__nombre = nombre
        self.__consultorios = []

    def obtenerCodigo(self):
        return self.__codigo

    def obtenerNombre(self):
        return self.__nombre

    def obtenerConsultorios(self):
        return self.__consultorios

    def agregarConsultorio(self, consultorio):
        if consultorio not in self.__consultorios:
            self.__consultorios.append(consultorio)
