from .persona import Persona

class PersonalSalud(Persona):
    def __init__(self, codigo, nombres, apellidos, fechaNacimiento, codigoProfesional):
        if type(self) is PersonalSalud:
            raise TypeError("PersonalSalud es una clase abstracta.")
        super().__init__(codigo, nombres, apellidos, fechaNacimiento)
        self.__codigoProfesional = codigoProfesional

    def obtenerCodigoProfesional(self):
        return self.__codigoProfesional

    def atenderPaciente(self):
        raise NotImplementedError("Las clases derivadas deben implementar este método.")
