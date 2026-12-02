from .personal_salud import PersonalSalud

class Medico(PersonalSalud):
    def __init__(self, codigo, nombres, apellidos, fechaNacimiento,
                 codigoProfesional, colegiatura, especialidad):
        super().__init__(codigo, nombres, apellidos, fechaNacimiento, codigoProfesional)
        self.__colegiatura = colegiatura
        self.__especialidad = especialidad

    def obtenerColegiatura(self):
        return self.__colegiatura

    def obtenerEspecialidad(self):
        return self.__especialidad

    def atenderPaciente(self):
        return "El médico realiza la atención y evaluación del paciente."

    def emitirReceta(self):
        return "El médico puede emitir una receta médica."
