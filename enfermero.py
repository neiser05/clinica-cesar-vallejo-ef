from .personal_salud import PersonalSalud

class Enfermero(PersonalSalud):
    def __init__(self, codigo, nombres, apellidos, fechaNacimiento,
                 codigoProfesional, areaTrabajo):
        super().__init__(codigo, nombres, apellidos, fechaNacimiento, codigoProfesional)
        self.__areaTrabajo = areaTrabajo

    def obtenerAreaTrabajo(self):
        return self.__areaTrabajo

    def atenderPaciente(self):
        return "El enfermero participa en la atención del paciente."

    def registrarSignos(self):
        return "El enfermero registra los signos vitales."
