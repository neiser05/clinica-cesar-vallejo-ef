from .persona import Persona

class Paciente(Persona):
    def __init__(self, codigo, nombres, apellidos, fechaNacimiento, dni):
        super().__init__(codigo, nombres, apellidos, fechaNacimiento)
        self.__dni = dni
        self.__historiaClinica = None

    def obtenerDni(self):
        return self.__dni

    def obtenerHistoriaClinica(self):
        return self.__historiaClinica

    def asignarHistoriaClinica(self, historia):
        self.__historiaClinica = historia
        historia.asignarPaciente(self)

    def solicitarCita(self):
        return "El paciente puede solicitar una cita."

    def consultarHistorial(self):
        if self.__historiaClinica is None:
            return "El paciente todavía no tiene historia clínica."
        return self.__historiaClinica.consultarHistoria()

    def actualizarDatos(self, nombres, apellidos):
        self._Persona__nombres = nombres
        self._Persona__apellidos = apellidos
