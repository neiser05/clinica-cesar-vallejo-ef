class Persona:
    def __init__(self, codigo, nombres, apellidos, fechaNacimiento):
        if type(self) is Persona:
            raise TypeError("Persona es una clase abstracta y no se instancia directamente.")
        self.__codigo = int(codigo)
        self.__nombres = nombres
        self.__apellidos = apellidos
        self.__fechaNacimiento = fechaNacimiento

    def obtenerCodigo(self):
        return self.__codigo

    def obtenerNombres(self):
        return self.__nombres

    def obtenerApellidos(self):
        return self.__apellidos

    def obtenerFechaNacimiento(self):
        return self.__fechaNacimiento

    def obtenerDatos(self):
        return {"codigo": self.__codigo, "nombres": self.__nombres,
                "apellidos": self.__apellidos, "fechaNacimiento": self.__fechaNacimiento}
