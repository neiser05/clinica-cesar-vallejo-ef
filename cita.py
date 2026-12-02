
class Cita:
    def __init__(self, codigo, paciente, fecha, hora, motivo, estado, medico, consultorio):
        self.__codigo = int(codigo)
        self.__paciente = paciente
        self.__fecha = fecha
        self.__hora = hora
        self.__motivo = motivo
        self.__estado = estado
        self.__medico = medico
        self.__consultorio = consultorio
        self.__atencionMedica = None

    def obtenerCodigo(self):
        return self.__codigo

    def obtenerPaciente(self):
        return self.__paciente

    def obtenerFecha(self):
        return self.__fecha

    def obtenerHora(self):
        return self.__hora

    def obtenerMotivo(self):
        return self.__motivo

    def obtenerEstado(self):
        return self.__estado

    def obtenerMedico(self):
        return self.__medico

    def obtenerConsultorio(self):
        return self.__consultorio

    def obtenerAtencionMedica(self):
        return self.__atencionMedica

    def asignarAtencionMedica(self, atencion):
        self.__atencionMedica = atencion

    def actualizarEstado(self, estado):
        self.__estado = estado

    def programarCita(self):
        return "Cita programada correctamente."

    def reprogramarCita(self, fecha, hora):
        self.__fecha = fecha
        self.__hora = hora

    def cancelarCita(self):
        self.__estado = "Cancelada"
