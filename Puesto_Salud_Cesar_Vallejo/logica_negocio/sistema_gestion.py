import csv
import os
from datetime import datetime, date
from functools import reduce

from .modelos import (
    Paciente, Medico, Enfermero, Especialidad, Consultorio, Cita,
    AtencionMedica, HistoriaClinica, RecetaMedica, DetalleReceta,
    Medicacion, Inventario, MovimientoInventario
)
from .validaciones import (
    validar_nombre_persona, validar_dni, validar_fecha_nacimiento,
    validar_codigo_profesional, validar_requerido, validar_fecha_cita
)



class SistemaCentroSalud:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia

    def __init__(self):
        if getattr(self, "_inicializado", False):
            return

        self.__pacientes = []
        self.__medicos = []
        self.__enfermeros = []
        self.__especialidades = []
        self.__consultorios = []
        self.__citas = []
        self.__atenciones = []
        self.__historias = []
        self.__recetas = []
        self.__detalles = []
        self.__medicaciones = []
        self.__inventarios = []
        self.__movimientos = []

        self.__carpetaDatos = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "datos"
        )

        os.makedirs(self.__carpetaDatos, exist_ok=True)
        self.cargarDatos()
        self.guardarDatos()

        self._inicializado = True


    def generarCodigo(self, lista):
        mayor = 0
        for objeto in lista:
            mayor = max(mayor, objeto.obtenerCodigo())
        return mayor + 1

    def buscarPorCodigo(self, lista, codigo):
        try:
            codigo = int(codigo)
        except (ValueError, TypeError):
            return None
        for objeto in lista:
            if objeto.obtenerCodigo() == codigo:
                return objeto
        return None

    def registrarPaciente(self, nombres, apellidos, fechaNacimiento, dni):
        try:
            nombres = validar_nombre_persona(nombres, "Los nombres")
            apellidos = validar_nombre_persona(apellidos, "Los apellidos")
            fechaNacimiento = validar_fecha_nacimiento(fechaNacimiento)
            dni = validar_dni(dni)
        except ValueError as error:
            return None, str(error)
        if any(p.obtenerDni() == dni for p in self.__pacientes):
            return None, "Ya existe un paciente con ese DNI."
        paciente = Paciente(self.generarCodigo(self.__pacientes), nombres, apellidos,
                            fechaNacimiento, dni)
        historia = HistoriaClinica(self.generarCodigo(self.__historias), str(date.today()))
        paciente.asignarHistoriaClinica(historia)
        self.__pacientes.append(paciente)
        self.__historias.append(historia)
        self.guardarDatos()
        return paciente, "Paciente registrado correctamente."

    def registrarEspecialidad(self, nombre):
        try:
            nombre = validar_requerido(nombre, "El nombre de la especialidad", 70)
        except ValueError as error:
            return None, str(error)
        if any(e.obtenerNombre().casefold() == nombre.casefold() for e in self.__especialidades):
            return None, "La especialidad ya existe."
        obj = Especialidad(self.generarCodigo(self.__especialidades), nombre)
        self.__especialidades.append(obj)
        self.guardarDatos()
        return obj, "Especialidad registrada correctamente."

    def registrarMedico(self, nombres, apellidos, fechaNacimiento,
                        codigoProfesional, colegiatura, especialidad):
        try:
            nombres = validar_nombre_persona(nombres, "Los nombres")
            apellidos = validar_nombre_persona(apellidos, "Los apellidos")
            fechaNacimiento = validar_fecha_nacimiento(fechaNacimiento)
            codigoProfesional = validar_codigo_profesional(codigoProfesional)
            colegiatura = validar_codigo_profesional(colegiatura, "La colegiatura")
            if especialidad not in self.__especialidades:
                raise ValueError("Selecciona una especialidad registrada.")
        except ValueError as error:
            return None, str(error)
        if any(x.obtenerCodigoProfesional() == codigoProfesional
               for x in self.__medicos + self.__enfermeros):
            return None, "El código profesional ya está registrado."
        if any(x.obtenerColegiatura() == colegiatura for x in self.__medicos):
            return None, "La colegiatura ya está registrada."
        obj = Medico(self.generarCodigo(self.__medicos), nombres, apellidos,
                     fechaNacimiento, codigoProfesional, colegiatura, especialidad)
        self.__medicos.append(obj)
        self.guardarDatos()
        return obj, "Médico registrado correctamente."

    def registrarEnfermero(self, nombres, apellidos, fechaNacimiento,
                           codigoProfesional, areaTrabajo):
        try:
            nombres = validar_nombre_persona(nombres, "Los nombres")
            apellidos = validar_nombre_persona(apellidos, "Los apellidos")
            fechaNacimiento = validar_fecha_nacimiento(fechaNacimiento)
            codigoProfesional = validar_codigo_profesional(codigoProfesional)
            areaTrabajo = validar_requerido(areaTrabajo, "El área de trabajo")
        except ValueError as error:
            return None, str(error)
        if any(x.obtenerCodigoProfesional() == codigoProfesional
               for x in self.__medicos + self.__enfermeros):
            return None, "El código profesional ya está registrado."
        obj = Enfermero(self.generarCodigo(self.__enfermeros), nombres, apellidos,
                        fechaNacimiento, codigoProfesional, areaTrabajo)
        self.__enfermeros.append(obj)
        self.guardarDatos()
        return obj, "Enfermero registrado correctamente."

    def registrarConsultorio(self, nombre, ubicacion, especialidad):
        try:
            nombre = validar_requerido(nombre, "El nombre del consultorio", 50)
            ubicacion = validar_requerido(ubicacion, "La ubicación", 100)
            if especialidad not in self.__especialidades:
                raise ValueError("Selecciona una especialidad registrada.")
        except ValueError as error:
            return None, str(error)
        if any(c.obtenerNombre().casefold() == nombre.casefold() for c in self.__consultorios):
            return None, "Ya existe un consultorio con ese nombre."
        obj = Consultorio(self.generarCodigo(self.__consultorios), nombre, ubicacion,
                          "Disponible", especialidad)
        self.__consultorios.append(obj)
        especialidad.agregarConsultorio(obj)
        self.guardarDatos()
        return obj, "Consultorio registrado correctamente."

    def registrarMedicacion(self, nombre, stockMinimo):
        try:
            nombre = validar_requerido(nombre, "El nombre del medicamento", 100)
            stockMinimo = int(stockMinimo)
            if stockMinimo < 0:
                raise ValueError("El stock mínimo no puede ser negativo.")
        except (ValueError, TypeError) as error:
            return None, str(error)
        if any(m.obtenerNombre().casefold() == nombre.casefold() for m in self.__medicaciones):
            return None, "Ese medicamento ya está registrado."
        med = Medicacion(self.generarCodigo(self.__medicaciones), nombre)
        inv = Inventario(self.generarCodigo(self.__inventarios), med, 0, stockMinimo)
        self.__medicaciones.append(med)
        self.__inventarios.append(inv)
        self.guardarDatos()
        return med, "Medicamento e inventario registrados."

    def programarCita(self, paciente, fecha, hora, motivo, medico, consultorio):
        try:
            fecha, hora = validar_fecha_cita(fecha, hora)
            motivo = validar_requerido(motivo, "El motivo de la cita", 250)
            if paciente not in self.__pacientes or medico not in self.__medicos or consultorio not in self.__consultorios:
                raise ValueError("Paciente, médico o consultorio no registrado.")
        except ValueError as error:
            return None, str(error)
        if consultorio.obtenerEstado() != "Disponible":
            return None, "El consultorio no está disponible."
        if medico.obtenerEspecialidad() is not consultorio.obtenerEspecialidad():
            return None, "La especialidad del médico no corresponde al consultorio."
        for c in self.__citas:
            if c.obtenerEstado() != "Cancelada" and c.obtenerFecha() == fecha and c.obtenerHora() == hora:
                if c.obtenerPaciente() is paciente or c.obtenerMedico() is medico or c.obtenerConsultorio() is consultorio:
                    return None, "El horario ya está ocupado para el paciente, médico o consultorio."
        cita = Cita(self.generarCodigo(self.__citas), paciente, fecha, hora,
                    motivo, "Pendiente", medico, consultorio)
        self.__citas.append(cita)
        self.guardarDatos()
        return cita, "Cita programada correctamente. Código: " + str(cita.obtenerCodigo())

    def cancelarCita(self, codigo):
        cita = self.buscarPorCodigo(self.__citas, codigo)
        if cita is None: return "No se encontró la cita."
        if cita.obtenerAtencionMedica() is not None:
            return "No se puede cancelar una cita que ya tiene atención registrada."
        cita.cancelarCita()
        self.guardarDatos()
        return "Cita cancelada correctamente."

    def reprogramarCita(self, codigo, fecha, hora):
        cita = self.buscarPorCodigo(self.__citas, codigo)
        if cita is None: return "No se encontró la cita."
        if cita.obtenerEstado() != "Pendiente": return "Solo se pueden reprogramar citas pendientes."
        try: fecha, hora = validar_fecha_cita(fecha, hora)
        except ValueError as error: return str(error)
        for otra in self.__citas:
            if otra is not cita and otra.obtenerEstado() != "Cancelada" and otra.obtenerFecha() == fecha and otra.obtenerHora() == hora:
                if (otra.obtenerPaciente() is cita.obtenerPaciente() or
                    otra.obtenerMedico() is cita.obtenerMedico() or
                    otra.obtenerConsultorio() is cita.obtenerConsultorio()):
                    return "El nuevo horario ya está ocupado."
        cita.reprogramarCita(fecha, hora)
        self.guardarDatos()
        return "Cita reprogramada correctamente."

    def registrarAtencion(self, cita, diagnostico, observaciones, signosVitales, enfermeros):
        diagnostico = str(diagnostico).strip()
        if not diagnostico: return None, "El diagnóstico es obligatorio."
        if cita.obtenerEstado() != "Pendiente" or cita.obtenerAtencionMedica() is not None:
            return None, "La cita no está pendiente o ya fue atendida."
        atencion = AtencionMedica(self.generarCodigo(self.__atenciones), diagnostico,
                                  observaciones, signosVitales)
        atencion.asignarCita(cita)
        for e in enfermeros: atencion.agregarEnfermero(e)
        cita.asignarAtencionMedica(atencion)
        cita.actualizarEstado("Atendida")
        self.__atenciones.append(atencion)
        historia = cita.obtenerPaciente().obtenerHistoriaClinica()
        if historia: historia.agregarRegistro(atencion)
        self.guardarDatos()
        return atencion, "Atención médica registrada correctamente."

    def registrarReceta(self, atencion, indicaciones, detalles):
        if not str(indicaciones).strip(): return None, "Las indicaciones generales son obligatorias."
        if not detalles: return None, "Una receta debe tener al menos un detalle."
        receta = RecetaMedica(self.generarCodigo(self.__recetas), str(date.today()), indicaciones, atencion)
        for dato in detalles:
            medicacion, cantidad, dosis, duracion = dato
            if int(cantidad) <= 0 or not str(dosis).strip() or not str(duracion).strip():
                return None, "Cada detalle requiere cantidad positiva, dosis y duración."
            detalle = DetalleReceta(dosis, duracion, cantidad, medicacion)
            receta.agregarDetalle(detalle)
            self.__detalles.append(detalle)
        atencion.generarReceta(receta)
        self.__recetas.append(receta)
        self.guardarDatos()
        return receta, "Receta médica registrada correctamente."

    def buscarInventarioPorMedicacion(self, medicacion):
        for inv in self.__inventarios:
            if inv.obtenerMedicacion() is medicacion: return inv
        return None

    def registrarMovimiento(self, inventario, tipo, cantidad):
        if not isinstance(cantidad, int) or cantidad <= 0:
            return "La cantidad debe ser un número entero mayor que cero."
        if tipo not in ("Entrada", "Salida"): return "Tipo de movimiento no válido."
        if inventario not in self.__inventarios: return "Selecciona un inventario registrado."
        mov = MovimientoInventario(self.generarCodigo(self.__movimientos), tipo, cantidad,
                                   datetime.now().strftime("%Y-%m-%d %H:%M:%S"), inventario)
        if tipo == "Entrada":
            inventario.registrarEntrada(cantidad, mov)
        elif not inventario.registrarSalida(cantidad, mov):
            return "Stock insuficiente. Disponible: " + str(inventario.consultarStock())
        self.__movimientos.append(mov)
        self.guardarDatos()
        return "Movimiento registrado. Stock actual: " + str(inventario.consultarStock())

    def consultarCitasOrdenadas(self):
        lista = self.__citas[:]
        for i in range(len(lista)-1):
            for j in range(len(lista)-i-1):
                a = lista[j].obtenerFecha()+" "+lista[j].obtenerHora()
                b = lista[j+1].obtenerFecha()+" "+lista[j+1].obtenerHora()
                if a > b: lista[j], lista[j+1] = lista[j+1], lista[j]
        return lista

    def buscarCitasPorDni(self, dni):
        return [c for c in self.__citas if c.obtenerPaciente().obtenerDni() == dni]

    def obtenerNombresMedicaciones(self):
        return list(map(lambda m: m.obtenerNombre(), self.__medicaciones))

    def calcularStockTotal(self):
        return reduce(lambda total, inv: total + inv.consultarStock(), self.__inventarios, 0)

    def obtenerPacientes(self): return self.__pacientes
    def obtenerMedicos(self): return self.__medicos
    def obtenerEnfermeros(self): return self.__enfermeros
    def obtenerEspecialidades(self): return self.__especialidades
    def obtenerConsultorios(self): return self.__consultorios
    def obtenerCitas(self): return self.__citas
    def obtenerAtenciones(self): return self.__atenciones
    def obtenerMedicaciones(self): return self.__medicaciones
    def obtenerInventarios(self): return self.__inventarios
    def obtenerHistorias(self): return self.__historias
    def obtenerMovimientos(self): return self.__movimientos

    def rutaArchivo(self, nombre):
        return os.path.join(self.__carpetaDatos, nombre)

    def leerCSV(self, nombre):
        ruta = self.rutaArchivo(nombre)
        if not os.path.exists(ruta) or os.path.getsize(ruta) == 0: return []
        with open(ruta, "r", newline="", encoding="utf-8-sig") as archivo:
            return list(csv.DictReader(archivo, delimiter=";"))

    def escribirCSV(self, nombre, encabezados, filas):
        with open(self.rutaArchivo(nombre), "w", newline="", encoding="utf-8-sig") as archivo:
            escritor = csv.writer(archivo, delimiter=";")
            escritor.writerow(encabezados)
            escritor.writerows(filas)

    def guardarDatos(self):
        filas = [[p.obtenerCodigo(),p.obtenerNombres(),p.obtenerApellidos(),p.obtenerFechaNacimiento(),p.obtenerDni()] for p in self.__pacientes]
        self.escribirCSV("pacientes.csv", ["codigo","nombres","apellidos","fechaNacimiento","dni"], filas)

        filas = [[e.obtenerCodigo(),e.obtenerNombre()] for e in self.__especialidades]
        self.escribirCSV("especialidades.csv", ["codigo","nombre"], filas)

        filas = [[m.obtenerCodigo(),m.obtenerNombres(),m.obtenerApellidos(),m.obtenerFechaNacimiento(),
                  m.obtenerCodigoProfesional(),m.obtenerColegiatura(),m.obtenerEspecialidad().obtenerCodigo()] for m in self.__medicos]
        self.escribirCSV("medicos.csv", ["codigo","nombres","apellidos","fechaNacimiento","codigoProfesional","colegiatura","especialidad"], filas)

        filas = [[e.obtenerCodigo(),e.obtenerNombres(),e.obtenerApellidos(),e.obtenerFechaNacimiento(),
                  e.obtenerCodigoProfesional(),e.obtenerAreaTrabajo()] for e in self.__enfermeros]
        self.escribirCSV("enfermeros.csv", ["codigo","nombres","apellidos","fechaNacimiento","codigoProfesional","areaTrabajo"], filas)

        filas = [[c.obtenerCodigo(),c.obtenerNombre(),c.obtenerUbicacion(),c.obtenerEstado(),c.obtenerEspecialidad().obtenerCodigo()] for c in self.__consultorios]
        self.escribirCSV("consultorios.csv", ["codigo","nombre","ubicacion","estado","especialidad"], filas)

        filas = [[m.obtenerCodigo(),m.obtenerNombre()] for m in self.__medicaciones]
        self.escribirCSV("medicaciones.csv", ["codigo","nombre"], filas)

        filas = [[i.obtenerCodigo(),i.obtenerStock(),i.obtenerStockMinimo(),i.obtenerMedicacion().obtenerCodigo()] for i in self.__inventarios]
        self.escribirCSV("inventarios.csv", ["codigo","stock","stockMinimo","medicacion"], filas)

        filas = [[h.obtenerCodigo(),h.obtenerFechaApertura(),h.obtenerPaciente().obtenerCodigo()] for h in self.__historias if h.obtenerPaciente()]
        self.escribirCSV("historias_clinicas.csv", ["codigo","fechaApertura","paciente"], filas)

        filas = [[c.obtenerCodigo(),c.obtenerFecha(),c.obtenerHora(),c.obtenerMotivo(),c.obtenerEstado(),
                  c.obtenerPaciente().obtenerCodigo(),c.obtenerMedico().obtenerCodigo(),c.obtenerConsultorio().obtenerCodigo()] for c in self.__citas]
        self.escribirCSV("citas.csv", ["codigo","fecha","hora","motivo","estado","paciente","medico","consultorio"], filas)

        filas = [[a.obtenerCodigo(),a.obtenerDiagnostico(),a.obtenerObservaciones(),a.obtenerSignosVitales(),a.obtenerCita().obtenerCodigo()] for a in self.__atenciones]
        self.escribirCSV("atenciones.csv", ["codigo","diagnostico","observaciones","signosVitales","cita"], filas)

        filas = [[a.obtenerCodigo(),e.obtenerCodigo()] for a in self.__atenciones for e in a.obtenerEnfermeros()]
        self.escribirCSV("atencion_enfermeros.csv", ["atencion","enfermero"], filas)

        filas = [[r.obtenerCodigo(),r.obtenerFecha(),r.obtenerIndicacionesGenerales(),r.obtenerAtencion().obtenerCodigo()] for r in self.__recetas]
        self.escribirCSV("recetas.csv", ["codigo","fecha","indicacionesGenerales","atencion"], filas)

        filas = [[r.obtenerCodigo(),d.obtenerMedicacion().obtenerCodigo(),d.obtenerDosis(),d.obtenerDuracion(),d.obtenerCantidad()]
                 for r in self.__recetas for d in r.obtenerDetalles()]
        self.escribirCSV("detalles_receta.csv", ["receta","medicacion","dosis","duracion","cantidad"], filas)

        filas = [[m.obtenerCodigo(),m.obtenerTipo(),m.obtenerCantidad(),m.obtenerFecha(),m.obtenerInventario().obtenerCodigo()] for m in self.__movimientos]
        self.escribirCSV("movimientos_inventario.csv", ["codigo","tipo","cantidad","fecha","inventario"], filas)

    def cargarDatos(self):
        for f in self.leerCSV("especialidades.csv"):
            self.__especialidades.append(Especialidad(f["codigo"],f["nombre"]))

        for f in self.leerCSV("pacientes.csv"):
            p = Paciente(f["codigo"],f["nombres"],f["apellidos"],f["fechaNacimiento"],f.get("dni",""))
            self.__pacientes.append(p)

        for f in self.leerCSV("medicos.csv"):
            esp = self.buscarPorCodigo(self.__especialidades,f.get("especialidad"))
            if esp:
                self.__medicos.append(Medico(f["codigo"],f["nombres"],f["apellidos"],f["fechaNacimiento"],
                    f.get("codigoProfesional",""),f.get("colegiatura",""),esp))

        for f in self.leerCSV("enfermeros.csv"):
            self.__enfermeros.append(Enfermero(f["codigo"],f["nombres"],f["apellidos"],f["fechaNacimiento"],
                f.get("codigoProfesional",""),f.get("areaTrabajo","")))

        for f in self.leerCSV("consultorios.csv"):
            esp = self.buscarPorCodigo(self.__especialidades,f.get("especialidad"))
            if esp:
                c = Consultorio(f["codigo"],f["nombre"],f["ubicacion"],f["estado"],esp)
                self.__consultorios.append(c); esp.agregarConsultorio(c)

        for f in self.leerCSV("medicaciones.csv"):
            self.__medicaciones.append(Medicacion(f["codigo"],f["nombre"]))

        for f in self.leerCSV("inventarios.csv"):
            med = self.buscarPorCodigo(self.__medicaciones,f.get("medicacion"))
            if med:
                self.__inventarios.append(Inventario(f["codigo"],med,f["stock"],f["stockMinimo"]))

        for f in self.leerCSV("historias_clinicas.csv"):
            p = self.buscarPorCodigo(self.__pacientes,f.get("paciente"))
            if p:
                h = HistoriaClinica(f["codigo"],f["fechaApertura"])
                p.asignarHistoriaClinica(h); self.__historias.append(h)

        # Si un paciente antiguo no tenía fila de historia, se crea su historia 1:1.
        for p in self.__pacientes:
            if p.obtenerHistoriaClinica() is None:
                h = HistoriaClinica(self.generarCodigo(self.__historias),str(date.today()))
                p.asignarHistoriaClinica(h); self.__historias.append(h)

        for f in self.leerCSV("citas.csv"):
            p = self.buscarPorCodigo(self.__pacientes,f.get("paciente"))
            m = self.buscarPorCodigo(self.__medicos,f.get("medico"))
            c = self.buscarPorCodigo(self.__consultorios,f.get("consultorio"))
            if p and m and c:
                self.__citas.append(Cita(f["codigo"],p,f["fecha"],f["hora"],f["motivo"],f["estado"],m,c))

        for f in self.leerCSV("atenciones.csv"):
            c = self.buscarPorCodigo(self.__citas,f.get("cita"))
            if c:
                a = AtencionMedica(f["codigo"],f["diagnostico"],f.get("observaciones",""),f["signosVitales"])
                a.asignarCita(c); c.asignarAtencionMedica(a); c.actualizarEstado("Atendida")
                self.__atenciones.append(a)
                h = c.obtenerPaciente().obtenerHistoriaClinica()
                if h: h.agregarRegistro(a)

        for f in self.leerCSV("atencion_enfermeros.csv"):
            a = self.buscarPorCodigo(self.__atenciones,f.get("atencion"))
            e = self.buscarPorCodigo(self.__enfermeros,f.get("enfermero"))
            if a and e: a.agregarEnfermero(e)

        for f in self.leerCSV("recetas.csv"):
            a = self.buscarPorCodigo(self.__atenciones,f.get("atencion"))
            if a:
                r = RecetaMedica(f["codigo"],f["fecha"],f["indicacionesGenerales"],a)
                a.generarReceta(r); self.__recetas.append(r)

        for f in self.leerCSV("detalles_receta.csv"):
            r = self.buscarPorCodigo(self.__recetas,f.get("receta"))
            m = self.buscarPorCodigo(self.__medicaciones,f.get("medicacion"))
            if r and m:
                d = DetalleReceta(f["dosis"],f["duracion"],f["cantidad"],m)
                r.agregarDetalle(d); self.__detalles.append(d)

        for f in self.leerCSV("movimientos_inventario.csv"):
            inv = self.buscarPorCodigo(self.__inventarios,f.get("inventario"))
            if inv:
                mov = MovimientoInventario(f["codigo"],f["tipo"],f["cantidad"],f["fecha"],inv)
                inv.agregarMovimiento(mov); self.__movimientos.append(mov)
