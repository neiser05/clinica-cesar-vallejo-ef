import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date

from logica_negocio.sistema_gestion import SistemaCentroSalud
from logica_negocio.validaciones import validar_nombre_persona


class CentroSaludApp:
    """Interfaz gráfica Tkinter para el SistemaCentroSalud existente."""

    def __init__(self, root):
        self.root = root
        self.sistema = SistemaCentroSalud()
        self.root.title("Centro de Salud | Sistema Integral de Gestión")
        self.root.geometry("1280x780")
        self.root.minsize(1050, 680)
        self.root.configure(bg="#F2F2F2")

        self.azul = "#333333"
        self.azul_claro = "#555555"
        self.fondo = "#F2F2F2"
        self.blanco = "#FFFFFF"
        self.texto = "#222222"
        self.verde = "#555555"
        self.rojo = "#444444"
        self.gris = "#666666"

        self.configurar_estilos()
        self.construir_estructura()
        self.mostrar_inicio()

    def configurar_estilos(self):
        estilo = ttk.Style()
        try:
            estilo.theme_use("clam")
        except tk.TclError:
            pass
        estilo.configure("Treeview", background="white", foreground=self.texto,
                         rowheight=30, fieldbackground="white", font=("Segoe UI", 9))
        estilo.configure("Treeview.Heading", background="#E5E5E5",
                         foreground=self.azul, font=("Segoe UI", 9, "bold"))
        estilo.map("Treeview", background=[("selected", "#D9D9D9")],
                   foreground=[("selected", self.texto)])
        estilo.configure("TCombobox", padding=6)
        estilo.configure("TEntry", padding=6)

    def construir_estructura(self):
        self.root.title("Puesto de Salud César Vallejo | Sistema de Gestión")
        self.root.geometry("900x820")
        self.root.minsize(780, 700)
        self.root.configure(bg="#F2F2F2")

        self.contenido = tk.Frame(self.root, bg="#F2F2F2")
        self.contenido.pack(fill="both", expand=True, padx=24, pady=18)

        self.estado = tk.StringVar(value="Sistema listo")
        pie = tk.Label(self.root, textvariable=self.estado, anchor="w",
                       bg="#E5E5E5", fg="#555555", padx=16, pady=7,
                       font=("Segoe UI", 8))
        pie.pack(fill="x", side="bottom")

    def limpiar_contenido(self):
        for widget in self.contenido.winfo_children():
            widget.destroy()

    def titulo_pagina(self, titulo, descripcion=""):
        tk.Label(self.contenido, text=titulo, bg=self.fondo, fg=self.azul,
                 font=("Segoe UI", 20, "bold")).pack(anchor="w")
        if descripcion:
            tk.Label(self.contenido, text=descripcion, bg=self.fondo, fg=self.gris,
                     font=("Segoe UI", 9)).pack(anchor="w", pady=(3, 16))
        else:
            tk.Frame(self.contenido, bg=self.fondo, height=14).pack()

    def tarjeta(self, padre, titulo, valor, color):
        marco = tk.Frame(padre, bg="white", highlightbackground="#D5D5D5",
                         highlightthickness=1)
        tk.Frame(marco, bg=color, width=5).pack(side="left", fill="y")
        interior = tk.Frame(marco, bg="white")
        interior.pack(side="left", fill="both", expand=True, padx=15, pady=13)
        tk.Label(interior, text=titulo.upper(), bg="white", fg=self.gris,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Label(interior, text=str(valor), bg="white", fg=self.azul,
                 font=("Segoe UI", 23, "bold")).pack(anchor="w", pady=(3, 0))
        return marco

    def mostrar_inicio(self):
        self.limpiar_contenido()
        marco = tk.Frame(self.contenido, bg="#F2F2F2")
        marco.place(relx=0.5, rely=0.47, anchor="center")

        tk.Label(marco, text="PUESTO DE SALUD CÉSAR VALLEJO",
                 bg="#F2F2F2", fg="#111111",
                 font=("Segoe UI", 22, "bold")).pack(pady=(0, 5))
        tk.Label(marco, text="Sistema de Gestión de Centro de Salud",
                 bg="#F2F2F2", fg="#555555",
                 font=("Segoe UI", 12)).pack(pady=(0, 24))

        botones = [
            ("Registrar paciente", lambda: self.abrir_formulario("pacientes")),
            ("Buscar paciente", self.buscar_paciente),
            ("Registrar cita", lambda: self.abrir_formulario("citas")),
            ("Consultar citas", lambda: self.mostrar_pagina("citas")),
            ("Personal y consultorios", self.abrir_submenu_personal),
            ("Atención médica y recetas", self.abrir_submenu_atencion),
            ("Medicamentos e inventario", self.abrir_submenu_inventario),
            ("Historias clínicas y reportes", self.abrir_submenu_consultas),
            ("Salir", self.salir),
        ]
        for texto, comando in botones:
            tk.Button(marco, text=texto, command=comando,
                      bg="white", fg="#202020", activebackground="#E5E5E5",
                      activeforeground="#333333", relief="solid", bd=1,
                      highlightthickness=0, font=("Segoe UI", 11, "bold"),
                      width=34, height=2, cursor="hand2").pack(pady=6)
        self.estado.set("Menú principal · Los registros se guardan automáticamente en archivos CSV")

    def abrir_submenu(self, titulo, opciones):
        ventana = tk.Toplevel(self.root)
        ventana.title(titulo)
        ventana.geometry("430x520")
        ventana.resizable(False, False)
        ventana.configure(bg="#F2F2F2")
        ventana.transient(self.root)
        tk.Label(ventana, text=titulo, bg="#333333", fg="white",
                 font=("Segoe UI", 15, "bold"), pady=17).pack(fill="x")
        marco = tk.Frame(ventana, bg="#F2F2F2")
        marco.pack(fill="both", expand=True, padx=35, pady=25)
        for texto, comando in opciones:
            tk.Button(marco, text=texto, command=lambda c=comando: (ventana.destroy(), c()),
                      bg="white", fg="#202020", activebackground="#E5E5E5",
                      relief="solid", bd=1, font=("Segoe UI", 10, "bold"),
                      width=34, height=2, cursor="hand2").pack(pady=7)
        tk.Button(marco, text="Volver", command=ventana.destroy,
                  bg="#E5E5E5", fg="#333333", relief="flat",
                  font=("Segoe UI", 10), width=34, height=2).pack(pady=(16, 4))

    def abrir_submenu_personal(self):
        self.abrir_submenu("Personal y consultorios", [
            ("Registrar especialidad", lambda: self.abrir_formulario("especialidades")),
            ("Registrar médico", lambda: self.abrir_formulario("medicos")),
            ("Registrar enfermero", lambda: self.abrir_formulario("enfermeros")),
            ("Registrar consultorio", lambda: self.abrir_formulario("consultorios")),
            ("Consultar personal", lambda: self.mostrar_pagina("medicos")),
        ])

    def abrir_submenu_atencion(self):
        self.abrir_submenu("Atención médica y recetas", [
            ("Registrar atención médica", lambda: self.abrir_formulario("atenciones")),
            ("Generar receta médica", self.formulario_receta),
            ("Consultar atenciones", lambda: self.mostrar_pagina("atenciones")),
        ])

    def abrir_submenu_inventario(self):
        self.abrir_submenu("Medicamentos e inventario", [
            ("Registrar medicamento", lambda: self.abrir_formulario("medicaciones")),
            ("Consultar inventario", lambda: self.mostrar_pagina("inventarios")),
            ("Registrar entrada o salida", self.formulario_movimiento),
            ("Consultar movimientos", lambda: self.mostrar_pagina("movimientos")),
        ])

    def abrir_submenu_consultas(self):
        self.abrir_submenu("Consultas y reportes", [
            ("Consultar historias clínicas", lambda: self.mostrar_pagina("historias")),
            ("Consultar pacientes", lambda: self.mostrar_pagina("pacientes")),
            ("Consultar médicos", lambda: self.mostrar_pagina("medicos")),
            ("Consultar enfermeros", lambda: self.mostrar_pagina("enfermeros")),
            ("Consultar inventario", lambda: self.mostrar_pagina("inventarios")),
        ])

    def buscar_paciente(self):
        ventana = tk.Toplevel(self.root)
        ventana.title("Buscar paciente")
        ventana.geometry("390x210")
        ventana.resizable(False, False)
        ventana.configure(bg="white")
        ventana.transient(self.root)
        tk.Label(ventana, text="BUSCAR PACIENTE", bg="#333333", fg="white",
                 font=("Segoe UI", 13, "bold"), pady=14).pack(fill="x")
        tk.Label(ventana, text="Ingresa el DNI (8 dígitos)", bg="white",
                 fg="#333333", font=("Segoe UI", 10, "bold")).pack(pady=(20, 6))
        entrada = ttk.Entry(ventana, font=("Segoe UI", 11), justify="center")
        entrada.pack(ipady=5, padx=30, fill="x")
        def buscar():
            dni = entrada.get().strip()
            if len(dni) != 8 or not dni.isdigit():
                messagebox.showwarning("DNI inválido", "El DNI debe tener exactamente 8 dígitos.", parent=ventana)
                return
            paciente = next((p for p in self.sistema.obtenerPacientes() if p.obtenerDni() == dni), None)
            if paciente is None:
                messagebox.showinfo("Sin resultados", "No existe un paciente con ese DNI.", parent=ventana)
                return
            messagebox.showinfo("Paciente encontrado",
                f"Código: {paciente.obtenerCodigo()}\nNombre: {paciente.obtenerNombres()} {paciente.obtenerApellidos()}\nDNI: {paciente.obtenerDni()}\nTeléfono: {paciente.obtenerTelefono()}\nCorreo: {paciente.obtenerEmail()}", parent=ventana)
        tk.Button(ventana, text="Buscar", command=buscar, bg="#333333", fg="white",
                  relief="flat", font=("Segoe UI", 10, "bold"), padx=25, pady=8).pack(pady=15)

    def obtener_filas(self, clave):
        if clave == "pacientes":
            return self.sistema.obtenerPacientes()
        if clave == "especialidades":
            return self.sistema.obtenerEspecialidades()
        if clave == "medicos":
            return self.sistema.obtenerMedicos()
        if clave == "enfermeros":
            return self.sistema.obtenerEnfermeros()
        if clave == "consultorios":
            return self.sistema.obtenerConsultorios()
        if clave == "medicaciones":
            return self.sistema.obtenerMedicaciones()
        if clave == "citas":
            return self.sistema.consultarCitasOrdenadas()
        if clave == "atenciones":
            return self.sistema.obtenerAtenciones()
        if clave == "inventarios":
            return self.sistema.obtenerInventarios()
        if clave == "movimientos":
            movimientos = []
            for inv in self.sistema.obtenerInventarios():
                movimientos.extend(inv.obtenerMovimientos())
            return movimientos
        if clave == "historias":
            return [p.obtenerHistoriaClinica() for p in self.sistema.obtenerPacientes()
                    if p.obtenerHistoriaClinica() is not None]
        return []

    def columnas_pagina(self, clave):
        configuracion = {
            "pacientes": ("Código", "Nombres", "Apellidos", "DNI", "Teléfono", "Correo"),
            "especialidades": ("Código", "Especialidad"),
            "medicos": ("Código", "Médico", "Colegiatura", "Especialidad", "Teléfono"),
            "enfermeros": ("Código", "Enfermero", "Código profesional", "Área", "Teléfono"),
            "consultorios": ("Código", "Consultorio", "Ubicación", "Especialidad", "Estado"),
            "medicaciones": ("Código", "Medicamento", "Presentación"),
            "citas": ("Código", "Paciente", "Fecha", "Hora", "Médico", "Consultorio", "Estado"),
            "atenciones": ("Código", "Cita", "Paciente", "Diagnóstico", "Signos vitales"),
            "inventarios": ("Código", "Medicamento", "Stock", "Stock mínimo", "Estado"),
            "movimientos": ("Código", "Medicamento", "Tipo", "Cantidad", "Fecha", "Motivo"),
            "historias": ("Código", "Paciente", "Fecha de apertura", "Atenciones"),
        }
        return configuracion[clave]

    def valores_fila(self, clave, obj):
        if clave == "pacientes":
            return (obj.obtenerCodigo(), obj.obtenerNombres(), obj.obtenerApellidos(),
                    obj.obtenerDni(), obj.obtenerTelefono(), obj.obtenerEmail())
        if clave == "especialidades":
            return (obj.obtenerCodigo(), obj.obtenerNombre())
        if clave == "medicos":
            return (obj.obtenerCodigo(), obj.obtenerNombres()+" "+obj.obtenerApellidos(),
                    obj.obtenerColegiatura(), obj.obtenerEspecialidad().obtenerNombre(),
                    obj.obtenerTelefono())
        if clave == "enfermeros":
            return (obj.obtenerCodigo(), obj.obtenerNombres()+" "+obj.obtenerApellidos(),
                    obj.obtenerCodigoProfesional(), obj.obtenerAreaTrabajo(), obj.obtenerTelefono())
        if clave == "consultorios":
            return (obj.obtenerCodigo(), obj.obtenerNombre(), obj.obtenerUbicacion(),
                    obj.obtenerEspecialidad().obtenerNombre(), obj.obtenerEstado())
        if clave == "medicaciones":
            return (obj.obtenerCodigo(), obj.obtenerNombre(), obj.obtenerPresentacion())
        if clave == "citas":
            return (obj.obtenerCodigo(), obj.obtenerPaciente().obtenerNombres()+" "+obj.obtenerPaciente().obtenerApellidos(),
                    obj.obtenerFecha(), obj.obtenerHora(),
                    obj.obtenerMedico().obtenerNombres()+" "+obj.obtenerMedico().obtenerApellidos(),
                    obj.obtenerConsultorio().obtenerNombre(), obj.obtenerEstado())
        if clave == "atenciones":
            return (obj.obtenerCodigo(), obj.obtenerCita().obtenerCodigo(),
                    obj.obtenerCita().obtenerPaciente().obtenerNombres(),
                    obj.obtenerDiagnostico(), obj.obtenerSignosVitales())
        if clave == "inventarios":
            estado = "Stock bajo" if obj.obtenerStock() <= obj.obtenerStockMinimo() else "Disponible"
            return (obj.obtenerCodigo(), obj.obtenerMedicacion().obtenerNombre(),
                    obj.obtenerStock(), obj.obtenerStockMinimo(), estado)
        if clave == "movimientos":
            return (obj.obtenerCodigo(), obj.obtenerInventario().obtenerMedicacion().obtenerNombre(),
                    obj.obtenerTipo(), obj.obtenerCantidad(), obj.obtenerFecha(), obj.obtenerMotivo())
        if clave == "historias":
            return (obj.obtenerCodigo(), obj.obtenerPaciente().obtenerNombres()+" "+obj.obtenerPaciente().obtenerApellidos(),
                    obj.obtenerFechaApertura(), len(obj.obtenerAtenciones()))
        return ()

    def mostrar_pagina(self, clave):
        self.pagina_actual = clave
        self.limpiar_contenido()
        titulos = {
            "pacientes": ("Pacientes", "Registro e información general de los pacientes."),
            "especialidades": ("Especialidades", "Catálogo de especialidades médicas."),
            "medicos": ("Médicos", "Personal médico y su especialidad."),
            "enfermeros": ("Enfermeros", "Personal de enfermería del centro de salud."),
            "consultorios": ("Consultorios", "Ambientes asignados a cada especialidad."),
            "medicaciones": ("Medicamentos", "Catálogo de medicamentos y presentaciones."),
            "citas": ("Citas médicas", "Programación, consulta, cancelación y reprogramación."),
            "atenciones": ("Atenciones médicas", "Atenciones registradas a partir de una cita."),
            "inventarios": ("Inventario", "Existencias y niveles mínimos de medicamentos."),
            "movimientos": ("Movimientos de inventario", "Entradas y salidas de medicamentos."),
            "historias": ("Historias clínicas", "Historial de atenciones por paciente."),
        }
        titulo, descripcion = titulos[clave]
        self.titulo_pagina(titulo, descripcion)

        barra = tk.Frame(self.contenido, bg=self.fondo)
        barra.pack(fill="x", pady=(0, 12))
        tk.Button(barra, text="← Menú principal", command=self.mostrar_inicio,
                  bg="#E5E5E5", fg=self.azul, relief="flat", padx=12, pady=9,
                  font=("Segoe UI", 9, "bold")).pack(side="left", padx=(0, 8))
        if clave in ("pacientes", "especialidades", "medicos", "enfermeros",
                     "consultorios", "medicaciones", "citas", "atenciones"):
            tk.Button(barra, text="＋  Nuevo registro",
                      command=lambda: self.abrir_formulario(clave),
                      bg=self.verde, fg="white", activebackground="#444444",
                      relief="flat", padx=15, pady=9,
                      font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side="left")
        if clave == "pacientes":
            tk.Button(barra, text="Buscar por DNI", command=self.buscar_paciente,
                      bg="white", fg=self.azul, relief="flat", padx=12, pady=9,
                      font=("Segoe UI", 9, "bold")).pack(side="left", padx=8)
        if clave == "atenciones":
            tk.Button(barra, text="＋  Generar receta médica",
                      command=self.formulario_receta,
                      bg="#555555", fg="white", relief="flat",
                      padx=15, pady=9, font=("Segoe UI", 9, "bold"),
                      cursor="hand2").pack(side="left", padx=8)
        if clave == "inventarios":
            tk.Button(barra, text="＋  Registrar entrada / salida",
                      command=self.formulario_movimiento,
                      bg=self.verde, fg="white", relief="flat",
                      padx=15, pady=9, font=("Segoe UI", 9, "bold"),
                      cursor="hand2").pack(side="left")
        if clave == "citas":
            tk.Button(barra, text="Cancelar cita", command=self.cancelar_cita_seleccionada,
                      bg="#E5E5E5", fg=self.rojo, relief="flat", padx=12, pady=9,
                      font=("Segoe UI", 9, "bold")).pack(side="left", padx=8)
            tk.Button(barra, text="Reprogramar", command=self.reprogramar_cita_seleccionada,
                      bg="#E5E5E5", fg=self.azul, relief="flat", padx=12, pady=9,
                      font=("Segoe UI", 9, "bold")).pack(side="left")
            tk.Button(barra, text="Buscar por DNI", command=self.buscar_citas_dni,
                      bg="white", fg=self.azul, relief="flat", padx=12, pady=9,
                      font=("Segoe UI", 9, "bold")).pack(side="left", padx=8)
        if clave == "historias":
            tk.Button(barra, text="Consultar historia seleccionada",
                      command=self.consultar_historia_seleccionada,
                      bg=self.azul_claro, fg="white", relief="flat",
                      padx=12, pady=9, font=("Segoe UI", 9, "bold")).pack(side="left")
        tk.Button(barra, text="↻  Actualizar", command=lambda: self.mostrar_pagina(clave),
                  bg="white", fg=self.azul, relief="flat", padx=12, pady=9,
                  font=("Segoe UI", 9, "bold")).pack(side="right")

        marco_tabla = tk.Frame(self.contenido, bg="white",
                               highlightbackground="#E5E5E5", highlightthickness=1)
        marco_tabla.pack(fill="both", expand=True)
        columnas = self.columnas_pagina(clave)
        self.tabla = ttk.Treeview(marco_tabla, columns=columnas, show="headings")
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=max(105, int(900/len(columnas))), anchor="w")
        scroll_y = ttk.Scrollbar(marco_tabla, orient="vertical", command=self.tabla.yview)
        scroll_x = ttk.Scrollbar(marco_tabla, orient="horizontal", command=self.tabla.xview)
        self.tabla.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        self.tabla.pack(side="top", fill="both", expand=True, padx=10, pady=(10, 0))
        scroll_y.pack(side="right", fill="y")
        scroll_x.pack(side="bottom", fill="x")
        self.objetos_tabla = {}
        for indice, obj in enumerate(self.obtener_filas(clave)):
            iid = str(indice)
            self.objetos_tabla[iid] = obj
            self.tabla.insert("", "end", iid=iid, values=self.valores_fila(clave, obj))
        self.estado.set(f"{titulo} · {len(self.objetos_tabla)} registro(s)")

    def opciones(self, clave):
        return self.obtener_filas(clave)

    def abrir_formulario(self, clave):
        nombres = {
            "pacientes": "Registrar paciente",
            "especialidades": "Registrar especialidad",
            "medicos": "Registrar médico",
            "enfermeros": "Registrar enfermero",
            "consultorios": "Registrar consultorio",
            "medicaciones": "Registrar medicamento",
            "citas": "Programar cita",
            "atenciones": "Registrar atención médica",
        }
        ventana = tk.Toplevel(self.root)
        ventana.title(nombres[clave])
        ventana.configure(bg="white")
        ventana.resizable(False, False)
        ventana.transient(self.root)
        ventana.grab_set()

        ancho = 520
        alto = 430 if clave == "pacientes" else (650 if clave in ("medicos", "citas", "atenciones") else 540)
        ventana.geometry(f"{ancho}x{alto}")
        tk.Label(ventana, text=nombres[clave], bg=self.azul, fg="white",
                 font=("Segoe UI", 15, "bold"), anchor="w", padx=22, pady=16).pack(fill="x")

        cont = tk.Frame(ventana, bg="white")
        cont.pack(fill="both", expand=True, padx=25, pady=15)

        campos = self.definicion_campos(clave)
        controles = {}
        for etiqueta, tipo, dato in campos:
            tk.Label(cont, text=etiqueta, bg="white", fg=self.texto,
                     font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(8, 3))
            if tipo == "combo":
                combo = ttk.Combobox(cont, state="readonly", font=("Segoe UI", 9))
                objetos = dato()
                clave_combo = {
                    "Especialidad": "especialidades",
                    "Médico": "medicos",
                    "Consultorio": "consultorios",
                    "Cita pendiente": "citas"
                }.get(etiqueta, "")
                combo["values"] = [self.etiqueta_objeto(clave_combo, o) for o in objetos]
                combo.pack(fill="x")
                controles[etiqueta] = (combo, objetos)
            elif tipo == "lista":
                lista = tk.Listbox(cont, selectmode="multiple", height=4,
                                   exportselection=False, font=("Segoe UI", 9))
                objetos = dato()
                lista.pack(fill="x")
                for obj in objetos:
                    lista.insert("end", self.etiqueta_objeto("enfermeros", obj))
                controles[etiqueta] = (lista, objetos)
            else:
                entrada = ttk.Entry(cont, font=("Segoe UI", 10), show="*" if tipo == "password" else "")
                entrada.pack(fill="x", ipady=3)
                controles[etiqueta] = entrada

        pie = tk.Frame(cont, bg="white")
        pie.pack(fill="x", pady=22)

        def obtener(etiqueta):
            control = controles[etiqueta]
            if isinstance(control, tuple):
                widget, objetos = control
                if isinstance(widget, tk.Listbox):
                    return [objetos[i] for i in widget.curselection()]
                indice = widget.current()
                if indice < 0:
                    raise ValueError("Selecciona una opción en " + etiqueta.lower() + ".")
                return objetos[indice]
            return control.get().strip()

        def guardar():
            try:
                resultado = self.procesar_formulario(clave, obtener)
                if isinstance(resultado, tuple):
                    objeto, mensaje = resultado
                else:
                    objeto, mensaje = True, resultado
                if objeto is None or objeto is False:
                    messagebox.showwarning("No se pudo registrar", mensaje, parent=ventana)
                    return
                messagebox.showinfo("Operación completada", mensaje, parent=ventana)
                ventana.destroy()
                self.mostrar_pagina(clave)
            except ValueError as error:
                messagebox.showwarning("Verifica los datos", str(error), parent=ventana)
            except Exception as error:
                messagebox.showerror("Error", "No se pudo completar la operación:\n" + str(error), parent=ventana)

        tk.Button(pie, text="Guardar registro", command=guardar, bg=self.verde,
                  fg="white", activebackground="#444444", relief="flat",
                  font=("Segoe UI", 10, "bold"), padx=18, pady=10).pack(side="right")
        tk.Button(pie, text="Cancelar", command=ventana.destroy, bg="#E5E5E5",
                  fg=self.texto, relief="flat", font=("Segoe UI", 10),
                  padx=18, pady=10).pack(side="right", padx=8)

    def definicion_campos(self, clave):
        campos = {
            "pacientes": [
                ("Nombres", "text", None), ("Apellidos", "text", None),
                ("Fecha de nacimiento (DD/MM/AAAA)", "text", None),
                ("DNI (8 dígitos)", "text", None)],
            "especialidades": [("Nombre de especialidad", "text", None)],
            "medicos": [
                ("Especialidad", "combo", self.sistema.obtenerEspecialidades),
                ("Nombres", "text", None), ("Apellidos", "text", None),
                ("Fecha de nacimiento (DD/MM/AAAA)", "text", None),
                ("Teléfono (9 dígitos)", "text", None), ("Dirección", "text", None),
                ("Código profesional", "text", None), ("Colegiatura", "text", None)],
            "enfermeros": [
                ("Nombres", "text", None), ("Apellidos", "text", None),
                ("Fecha de nacimiento (DD/MM/AAAA)", "text", None),
                ("Teléfono (9 dígitos)", "text", None), ("Dirección", "text", None),
                ("Código profesional", "text", None), ("Área de trabajo", "text", None)],
            "consultorios": [
                ("Especialidad", "combo", self.sistema.obtenerEspecialidades),
                ("Nombre o número", "text", None), ("Ubicación", "text", None)],
            "medicaciones": [
                ("Nombre del medicamento", "text", None),
                ("Presentación", "text", None), ("Stock mínimo", "text", None)],
            "citas": [
                ("DNI del paciente (8 dígitos)", "text", None),
                ("Médico", "combo", self.sistema.obtenerMedicos),
                ("Consultorio", "combo", self.sistema.obtenerConsultorios),
                ("Fecha (DD/MM/AAAA)", "text", None), ("Hora (HH:MM)", "text", None),
                ("Motivo", "text", None)],
            "atenciones": [
                ("Cita pendiente", "combo", self.citas_pendientes),
                ("Diagnóstico", "text", None), ("Observaciones", "text", None),
                ("Signos vitales", "text", None),
                ("Enfermeros participantes (opcional)", "lista", self.sistema.obtenerEnfermeros)],
        }
        return campos[clave]

    def etiqueta_objeto(self, clave, obj):
        if clave == "pacientes":
            return f'{obj.obtenerCodigo()} - {obj.obtenerNombres()} {obj.obtenerApellidos()} (DNI {obj.obtenerDni()})'
        if clave == "medicos":
            return f'{obj.obtenerCodigo()} - {obj.obtenerNombres()} {obj.obtenerApellidos()} ({obj.obtenerEspecialidad().obtenerNombre()})'
        if clave == "enfermeros":
            return f'{obj.obtenerCodigo()} - {obj.obtenerNombres()} {obj.obtenerApellidos()}'
        if clave == "consultorios":
            return f'{obj.obtenerCodigo()} - {obj.obtenerNombre()} ({obj.obtenerEspecialidad().obtenerNombre()})'
        if clave == "especialidades":
            return f'{obj.obtenerCodigo()} - {obj.obtenerNombre()}'
        if clave == "citas":
            return f'{obj.obtenerCodigo()} - {obj.obtenerFecha()} {obj.obtenerHora()} - {obj.obtenerPaciente().obtenerNombres()}'
        return str(obj)

    def citas_pendientes(self):
        return [c for c in self.sistema.obtenerCitas() if c.obtenerEstado() == "Pendiente"]

    def validar_fecha(self, texto, nacimiento=False):
        try:
            valor = datetime.strptime(texto, "%d/%m/%Y").date()
        except ValueError:
            raise ValueError("La fecha debe tener formato DD/MM/AAAA.")
        if nacimiento and valor >= date.today():
            raise ValueError("La fecha de nacimiento debe ser anterior a hoy.")
        if not nacimiento and valor < date.today():
            raise ValueError("No se permiten fechas pasadas.")
        return valor.strftime("%Y-%m-%d")

    def procesar_formulario(self, clave, obtener):
        if clave == "pacientes":
            nombres, apellidos = obtener("Nombres"), obtener("Apellidos")
            self.validar_nombre(nombres); self.validar_nombre(apellidos)
            fecha = self.validar_fecha(obtener("Fecha de nacimiento (DD/MM/AAAA)"), True)
            dni = obtener("DNI (8 dígitos)")
            if len(dni) != 8 or not dni.isdigit():
                raise ValueError("El DNI debe tener exactamente 8 dígitos.")
            return self.sistema.registrarPaciente(
                nombres.title(), apellidos.title(), fecha,
                "", "", dni, "")
        if clave == "especialidades":
            nombre = obtener("Nombre de especialidad")
            if not nombre: raise ValueError("Escribe el nombre de la especialidad.")
            return self.sistema.registrarEspecialidad(nombre.title())
        if clave == "medicos":
            nombres, apellidos = obtener("Nombres"), obtener("Apellidos")
            self.validar_nombre(nombres); self.validar_nombre(apellidos)
            fecha = self.validar_fecha(obtener("Fecha de nacimiento (DD/MM/AAAA)"), True)
            return self.sistema.registrarMedico(
                nombres.title(), apellidos.title(), fecha,
                obtener("Teléfono (9 dígitos)"), obtener("Dirección"),
                obtener("Código profesional"), obtener("Colegiatura"), obtener("Especialidad"))
        if clave == "enfermeros":
            nombres, apellidos = obtener("Nombres"), obtener("Apellidos")
            self.validar_nombre(nombres); self.validar_nombre(apellidos)
            fecha = self.validar_fecha(obtener("Fecha de nacimiento (DD/MM/AAAA)"), True)
            return self.sistema.registrarEnfermero(
                nombres.title(), apellidos.title(), fecha,
                obtener("Teléfono (9 dígitos)"), obtener("Dirección"),
                obtener("Código profesional"), obtener("Área de trabajo"))
        if clave == "consultorios":
            return self.sistema.registrarConsultorio(
                obtener("Nombre o número"), obtener("Ubicación"), obtener("Especialidad"))
        if clave == "medicaciones":
            try: minimo = int(obtener("Stock mínimo"))
            except ValueError: raise ValueError("El stock mínimo debe ser un número entero.")
            if minimo < 0: raise ValueError("El stock mínimo no puede ser negativo.")
            return self.sistema.registrarMedicacion(
                obtener("Nombre del medicamento").title(), obtener("Presentación"), minimo)
        if clave == "citas":
            fecha = self.validar_fecha(obtener("Fecha (DD/MM/AAAA)"))
            hora = obtener("Hora (HH:MM)")
            try: datetime.strptime(hora, "%H:%M")
            except ValueError: raise ValueError("La hora debe tener formato HH:MM (24 horas).")
            motivo = obtener("Motivo")
            if not motivo: raise ValueError("Escribe el motivo de la cita.")
            dni = obtener("DNI del paciente (8 dígitos)")
            if len(dni) != 8 or not dni.isdigit():
                raise ValueError("El DNI debe tener exactamente 8 dígitos.")
            paciente = next(
                (p for p in self.sistema.obtenerPacientes()
                 if p.obtenerDni() == dni), None
            )
            if paciente is None:
                raise ValueError("No existe un paciente registrado con ese DNI.")
            return self.sistema.programarCita(
                paciente, fecha, hora, motivo,
                obtener("Médico"), obtener("Consultorio"))
        if clave == "atenciones":
            cita = obtener("Cita pendiente")
            diagnostico = obtener("Diagnóstico")
            if not diagnostico: raise ValueError("El diagnóstico es obligatorio.")
            return self.sistema.registrarAtencion(
                cita, diagnostico, obtener("Observaciones"),
                obtener("Signos vitales"), obtener("Enfermeros participantes (opcional)"))
        return None, "Operación no disponible."

    def validar_nombre(self, valor):
        return validar_nombre_persona(valor, "El nombre")

    def seleccionar_objeto(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Selecciona un registro", "Selecciona primero una fila de la tabla.", parent=self.root)
            return None
        return self.objetos_tabla.get(seleccion[0])

    def cancelar_cita_seleccionada(self):
        cita = self.seleccionar_objeto()
        if cita is None: return
        if not messagebox.askyesno("Confirmar", f"¿Cancelar la cita N.º {cita.obtenerCodigo()}?", parent=self.root):
            return
        mensaje = self.sistema.cancelarCita(cita.obtenerCodigo())
        messagebox.showinfo("Resultado", mensaje, parent=self.root)
        self.mostrar_pagina("citas")

    def reprogramar_cita_seleccionada(self):
        cita = self.seleccionar_objeto()
        if cita is None: return
        ventana = tk.Toplevel(self.root)
        ventana.title("Reprogramar cita")
        ventana.geometry("360x240")
        ventana.configure(bg="white")
        ventana.transient(self.root); ventana.grab_set()
        tk.Label(ventana, text="Nueva fecha (DD/MM/AAAA)", bg="white").pack(anchor="w", padx=20, pady=(20, 4))
        fecha = ttk.Entry(ventana); fecha.pack(fill="x", padx=20)
        tk.Label(ventana, text="Nueva hora (HH:MM)", bg="white").pack(anchor="w", padx=20, pady=(12, 4))
        hora = ttk.Entry(ventana); hora.pack(fill="x", padx=20)
        def guardar():
            try:
                f = self.validar_fecha(fecha.get())
                datetime.strptime(hora.get(), "%H:%M")
                msg = self.sistema.reprogramarCita(cita.obtenerCodigo(), f, hora.get())
                messagebox.showinfo("Resultado", msg, parent=ventana)
                ventana.destroy(); self.mostrar_pagina("citas")
            except ValueError as e:
                messagebox.showwarning("Dato inválido", str(e), parent=ventana)
        tk.Button(ventana, text="Guardar cambios", command=guardar, bg=self.verde,
                  fg="white", relief="flat", padx=14, pady=8).pack(pady=18)

    def buscar_citas_dni(self):
        ventana = tk.Toplevel(self.root)
        ventana.title("Buscar citas por DNI")
        ventana.geometry("360x180")
        ventana.configure(bg="white")
        tk.Label(ventana, text="Ingresa el DNI (8 dígitos)", bg="white",
                 font=("Segoe UI", 10, "bold")).pack(pady=(22, 8))
        entrada = ttk.Entry(ventana); entrada.pack(fill="x", padx=25)
        def buscar():
            dni = entrada.get().strip()
            if len(dni) != 8 or not dni.isdigit():
                messagebox.showwarning("DNI inválido", "El DNI debe tener exactamente 8 dígitos.", parent=ventana); return
            citas = self.sistema.buscarCitasPorDni(dni)
            ventana.destroy()
            self.mostrar_pagina("citas")
            for iid, cita in self.objetos_tabla.items():
                if cita.obtenerPaciente().obtenerDni() == dni:
                    self.tabla.selection_add(iid)
                    self.tabla.see(iid)
        tk.Button(ventana, text="Buscar", command=buscar, bg=self.azul_claro,
                  fg="white", relief="flat", padx=20, pady=8).pack(pady=15)

    def consultar_historia_seleccionada(self):
        historia = self.seleccionar_objeto()
        if historia is None: return
        ventana = tk.Toplevel(self.root)
        ventana.title("Historia clínica")
        ventana.geometry("620x460")
        ventana.configure(bg="white")
        paciente = historia.obtenerPaciente()
        tk.Label(ventana, text=f"Historia clínica N.º {historia.obtenerCodigo()}",
                 bg=self.azul, fg="white", font=("Segoe UI", 14, "bold"),
                 padx=18, pady=14).pack(fill="x")
        texto = tk.Text(ventana, wrap="word", font=("Consolas", 10), padx=15, pady=15)
        texto.pack(fill="both", expand=True, padx=15, pady=15)
        texto.insert("end", f"Paciente: {paciente.obtenerNombres()} {paciente.obtenerApellidos()}\n")
        texto.insert("end", f"DNI: {paciente.obtenerDni()}\n")
        texto.insert("end", f"Fecha de apertura: {historia.obtenerFechaApertura()}\n")
        texto.insert("end", "-"*55 + "\n")
        texto.insert("end", historia.consultarHistoria())
        texto.configure(state="disabled")

    def formulario_receta(self):
        atenciones = self.sistema.obtenerAtenciones()
        medicamentos = self.sistema.obtenerMedicaciones()
        if not atenciones:
            messagebox.showwarning("Sin atenciones", "Primero registra una atención médica.", parent=self.root)
            return
        if not medicamentos:
            messagebox.showwarning("Sin medicamentos", "Primero registra al menos un medicamento.", parent=self.root)
            return

        ventana = tk.Toplevel(self.root)
        ventana.title("Generar receta médica")
        ventana.geometry("650x650")
        ventana.configure(bg="white")
        ventana.transient(self.root)
        ventana.grab_set()

        tk.Label(ventana, text="Generar receta médica", bg=self.azul, fg="white",
                 font=("Segoe UI", 15, "bold"), padx=20, pady=15).pack(fill="x")
        cont = tk.Frame(ventana, bg="white")
        cont.pack(fill="both", expand=True, padx=22, pady=15)

        tk.Label(cont, text="Atención médica", bg="white", fg=self.texto,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        combo_atencion = ttk.Combobox(cont, state="readonly",
            values=[f'{a.obtenerCodigo()} - {a.obtenerCita().obtenerPaciente().obtenerNombres()} '
                    f'| {a.obtenerDiagnostico()}' for a in atenciones])
        combo_atencion.pack(fill="x", pady=(4, 10))
        combo_atencion.current(0)

        tk.Label(cont, text="Indicaciones generales", bg="white", fg=self.texto,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        indicaciones = ttk.Entry(cont)
        indicaciones.pack(fill="x", pady=(4, 12))

        tk.Label(cont, text="Medicamento", bg="white", fg=self.texto,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        combo_med = ttk.Combobox(cont, state="readonly",
            values=[f'{m.obtenerCodigo()} - {m.obtenerNombre()} ({m.obtenerPresentacion()})'
                    for m in medicamentos])
        combo_med.pack(fill="x", pady=(4, 10))
        combo_med.current(0)

        campos = {}
        for label in ("Cantidad", "Dosis", "Frecuencia", "Duración"):
            tk.Label(cont, text=label, bg="white", fg=self.texto,
                     font=("Segoe UI", 9, "bold")).pack(anchor="w")
            ent = ttk.Entry(cont)
            ent.pack(fill="x", pady=(3, 8))
            campos[label] = ent

        detalles = []
        tk.Label(cont, text="Medicamentos agregados a la receta", bg="white",
                 fg=self.texto, font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(5, 3))
        lista = tk.Listbox(cont, height=5, font=("Segoe UI", 9))
        lista.pack(fill="both", expand=True)

        def agregar():
            try:
                cantidad = int(campos["Cantidad"].get())
                if cantidad <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showwarning("Cantidad inválida", "La cantidad debe ser un entero mayor que cero.", parent=ventana)
                return
            dosis = campos["Dosis"].get().strip()
            frecuencia = campos["Frecuencia"].get().strip()
            duracion = campos["Duración"].get().strip()
            if not dosis or not frecuencia or not duracion:
                messagebox.showwarning("Datos incompletos", "Completa dosis, frecuencia y duración.", parent=ventana)
                return
            med = medicamentos[combo_med.current()]
            detalles.append([med, cantidad, dosis, frecuencia, duracion])
            lista.insert("end", f"{med.obtenerNombre()} | {cantidad} | {dosis} | {frecuencia} | {duracion}")
            for entrada in campos.values():
                entrada.delete(0, "end")

        def guardar():
            if not detalles:
                messagebox.showwarning("Receta vacía", "Agrega al menos un medicamento.", parent=ventana)
                return
            texto = indicaciones.get().strip()
            if not texto:
                messagebox.showwarning("Dato requerido", "Escribe las indicaciones generales.", parent=ventana)
                return
            atencion = atenciones[combo_atencion.current()]
            receta, mensaje = self.sistema.registrarReceta(atencion, texto, detalles)
            if receta is None:
                messagebox.showwarning("No se pudo guardar", mensaje, parent=ventana)
                return
            messagebox.showinfo("Receta registrada", mensaje, parent=ventana)
            ventana.destroy()
            self.mostrar_pagina("atenciones")

        botones = tk.Frame(cont, bg="white")
        botones.pack(fill="x", pady=10)
        tk.Button(botones, text="Agregar medicamento", command=agregar,
                  bg="#E5E5E5", fg=self.azul, relief="flat",
                  padx=12, pady=8).pack(side="left")
        tk.Button(botones, text="Guardar receta", command=guardar,
                  bg=self.verde, fg="white", relief="flat",
                  padx=16, pady=8).pack(side="right")

    def formulario_movimiento(self):
        inventarios = self.sistema.obtenerInventarios()
        if not inventarios:
            messagebox.showwarning("Sin inventario", "Primero registra un medicamento.", parent=self.root); return
        ventana = tk.Toplevel(self.root)
        ventana.title("Movimiento de inventario")
        ventana.geometry("450x390")
        ventana.configure(bg="white"); ventana.transient(self.root); ventana.grab_set()
        tk.Label(ventana, text="Registrar entrada o salida", bg=self.azul, fg="white",
                 font=("Segoe UI", 14, "bold"), padx=18, pady=14).pack(fill="x")
        tk.Label(ventana, text="Medicamento", bg="white").pack(anchor="w", padx=22, pady=(18, 4))
        combo = ttk.Combobox(ventana, state="readonly",
            values=[f'{i.obtenerCodigo()} - {i.obtenerMedicacion().obtenerNombre()} (Stock: {i.obtenerStock()})' for i in inventarios])
        combo.pack(fill="x", padx=22); combo.current(0)
        tk.Label(ventana, text="Tipo de movimiento", bg="white").pack(anchor="w", padx=22, pady=(12, 4))
        tipo = ttk.Combobox(ventana, state="readonly", values=["Entrada", "Salida"])
        tipo.pack(fill="x", padx=22); tipo.current(0)
        tk.Label(ventana, text="Cantidad", bg="white").pack(anchor="w", padx=22, pady=(12, 4))
        cantidad = ttk.Entry(ventana); cantidad.pack(fill="x", padx=22)
        tk.Label(ventana, text="Motivo", bg="white").pack(anchor="w", padx=22, pady=(12, 4))
        motivo = ttk.Entry(ventana); motivo.pack(fill="x", padx=22)
        def guardar():
            try:
                n = int(cantidad.get())
                if n <= 0: raise ValueError
            except ValueError:
                messagebox.showwarning("Cantidad inválida", "Ingresa una cantidad entera mayor que cero.", parent=ventana); return
            if not motivo.get().strip():
                messagebox.showwarning("Dato requerido", "Escribe el motivo del movimiento.", parent=ventana); return
            msg = self.sistema.registrarMovimiento(inventarios[combo.current()], tipo.get(), n, motivo.get().strip())
            if msg.startswith("Stock insuficiente") or msg.startswith("La cantidad"):
                messagebox.showwarning("No se pudo registrar", msg, parent=ventana)
            else:
                messagebox.showinfo("Movimiento registrado", msg, parent=ventana)
                ventana.destroy()
                if getattr(self, "pagina_actual", "") == "movimientos":
                    self.mostrar_pagina("movimientos")
                else:
                    self.mostrar_pagina("inventarios")
        tk.Button(ventana, text="Registrar movimiento", command=guardar,
                  bg=self.verde, fg="white", relief="flat", padx=18, pady=9).pack(pady=20)

    def salir(self):
        if messagebox.askyesno("Salir", "¿Deseas guardar los datos y cerrar el sistema?", parent=self.root):
            self.sistema.guardarDatos()
            self.root.destroy()


def iniciar():
    raiz = tk.Tk()
    CentroSaludApp(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    iniciar()
