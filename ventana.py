from tkinter import *
import tkinter as tk
from tkinter import messagebox
from calculo import Calculo
import re

class Ventana(Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.pack(fill=BOTH, expand=True)
        self.config(bg="#E2C7BA")
        self.interfaz()

    def interfaz(self):
        frame1 = Frame(self, bg="#E2C7BA")
        frame1.pack(expand=True, fill=BOTH, padx=20, pady=20)

        self.crear_campos_personales(frame1)
        self.crear_seccion_plazo(frame1)
        self.crear_objetivo(frame1)
        self.crear_boton_iniciar(frame1)

    def crear_campos_personales(self, frame):
        font_large = ("Verdana", 14)
        font_medium = ("Verdana", 12)

        Label(frame, text="Datos Personales", bg="#E2C7BA", font=font_large).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        Label(frame, text="Nombre:", bg="#E2C7BA", font=font_medium).grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.nombre_entry = Entry(frame, width=20, font=font_medium)
        self.nombre_entry.grid(row=1, column=1, pady=5)

        Label(frame, text="Teléfono:", bg="#E2C7BA", font=font_medium).grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.telefono_entry = Entry(frame, width=20, font=font_medium)
        self.telefono_entry.grid(row=2, column=1, pady=5)

        Label(frame, text="Correo:", bg="#E2C7BA", font=font_medium).grid(row=3, column=0, sticky="e", padx=5, pady=5)
        self.correo_entry = Entry(frame, width=20, font=font_medium)
        self.correo_entry.grid(row=3, column=1, pady=5)

        Label(frame, text="Edad:", bg="#E2C7BA", font=font_medium).grid(row=4, column=0, sticky="e", padx=5, pady=5)
        self.edad_entry = Entry(frame, width=20, font=font_medium)
        self.edad_entry.grid(row=4, column=1, pady=5)

        Label(frame, text="Ingresos mensuales:", bg="#E2C7BA", font=font_medium).grid(row=5, column=0, sticky="e", padx=5, pady=5)
        self.ingresos_entry = Entry(frame, width=20, font=font_medium)
        self.ingresos_entry.grid(row=5, column=1, pady=5)

        Label(frame, text="Egresos mensuales:", bg="#E2C7BA", font=font_medium).grid(row=6, column=0, sticky="e", padx=5, pady=5)
        self.egresos_entry = Entry(frame, width=20, font=font_medium)
        self.egresos_entry.grid(row=6, column=1, pady=5)

        Label(frame, text="Egresos mensuales hormiga:", bg="#E2C7BA", font=font_medium).grid(row=7, column=0, sticky="e", padx=5, pady=5)
        self.egresosh_entry = Entry(frame, width=20, font=font_medium)
        self.egresosh_entry.grid(row=7, column=1, pady=5)

    def crear_seccion_plazo(self, frame):
        font_large = ("Verdana", 14)
        font_medium = ("Verdana", 12)

        Label(frame, text="Plazo", bg="#E2C7BA", font=font_large).grid(row=8, column=0, columnspan=3, pady=(20, 10))

        self.var = StringVar()
        self.var.set("Ninguno")

        self.boton1 = Radiobutton(frame, text="Corto (3 meses)", variable=self.var, value="Corto", command=self.mostrar_seleccion, bg="#E2C7BA", font=font_medium)
        self.boton2 = Radiobutton(frame, text="Mediano (6 meses)", variable=self.var, value="Mediano", command=self.mostrar_seleccion, bg="#E2C7BA", font=font_medium)
        self.boton3 = Radiobutton(frame, text="Largo (12 meses)", variable=self.var, value="Largo", command=self.mostrar_seleccion, bg="#E2C7BA", font=font_medium)

        self.boton1.grid(row=9, column=0, columnspan=3, padx=(20, 0), pady=5)
        self.boton2.grid(row=10, column=0, columnspan=3, padx=(20, 0), pady=5)
        self.boton3.grid(row=11, column=0, columnspan=3, padx=(20, 0), pady=5)

        self.etiqueta = Label(frame, text="Plazo seleccionado: Ninguno", bg="#E2C7BA", font=font_medium)
        self.etiqueta.grid(row=12, column=0, columnspan=3, pady=10)


    def crear_objetivo(self, frame):
        font_large = ("Verdana", 14)
        font_medium = ("Verdana", 12)

        Label(frame, text="Objetivo:", bg="#E2C7BA", font=font_large).grid(row=13, column=0, columnspan=2, pady=(20, 10))
        self.objetivo_entry = Entry(frame, width=20, font=font_medium)
        self.objetivo_entry.grid(row=14, column=0, columnspan=2, pady=5, padx=10, sticky="we")

    def crear_boton_iniciar(self, frame):
        iniciar_button = Button(frame, text="Iniciar", command=self.iniciar_plan, font=("Verdana", 12))
        iniciar_button.grid(row=15, column=0, columnspan=2, pady=20)

    def mostrar_seleccion(self):
        seleccion = self.var.get()
        self.etiqueta.config(text=f"Seleccionado: {seleccion}")

    def iniciar_plan(self):
        # Lógica para procesar los datos ingresados
        nombre = self.nombre_entry.get()
        telefono = self.telefono_entry.get()
        correo = self.correo_entry.get()
        edad = self.edad_entry.get()
        ingresos = self.ingresos_entry.get()
        ingresos = self.ingresos_entry.get()
        egresos = self.egresos_entry.get()
        egresosh = self.egresosh_entry.get()
        plazo_seleccionado = self.var.get()
        objetivo = self.objetivo_entry.get()

        datos_personales = {
            "Nombre": nombre,
            "Teléfono": telefono,
            "Correo": correo,
            "Edad": edad,
            "Ingresos mensuales": ingresos,
            "Egresos mensuales": egresos,
            "Egresos mensuales hormiga": egresosh
        }

        # Validar los datos ingresados
        if not self.validar_nombre(nombre):
            self.mostrar_mensaje_error("Nombre inválido")
            return
        if not self.validar_telefono(telefono):
            self.mostrar_mensaje_error("Teléfono inválido")
            return
        if not self.validar_correo(correo):
            self.mostrar_mensaje_error("Correo inválido")
            return
        if not self.validar_edad(edad):
            self.mostrar_mensaje_error("Edad inválida")
            return
        if not self.validar_numerico_positivo(ingresos):
            self.mostrar_mensaje_error("Ingresos inválidos")
            return
        if not self.validar_numerico_positivo(egresos):
            self.mostrar_mensaje_error("Egresos inválidos")
            return
        if not self.validar_numerico_positivo(egresosh):
            self.mostrar_mensaje_error("Egresos hormiga inválidos")
            return
        if plazo_seleccionado not in ["Corto", "Mediano", "Largo"]:
            self.mostrar_mensaje_error("Plazo no seleccionado")
            return
        if not self.validar_numerico_positivo(objetivo):
            self.mostrar_mensaje_error("Objetivo inválido")
            return

        # Calcular el plan de ahorro mes por mes
        resultado = Calculo.calcular_plan_ahorro(ingresos, egresos, egresosh, plazo_seleccionado, objetivo)

        # Obtener el resumen mes por mes del resultado
        resumen_mes_por_mes = resultado["resumen_mes_por_mes"]

        # Llamar a la función para generar el reporte
        Calculo.generar_reporte(self.master, datos_personales, plazo_seleccionado, objetivo, resumen_mes_por_mes, resultado)

    def validar_nombre(self, nombre):
        return all(char.isalpha() or char.isspace() for char in nombre)

    def validar_telefono(self, telefono):
        return telefono.isdigit() and len(telefono) == 10

    def validar_correo(self, correo):
        return bool(re.match(r"[^@]+@[^@]+\.[^@]+", correo))

    def validar_edad(self, edad):
        return edad.isdigit() and 0 < int(edad) < 100

    def validar_numerico_positivo(self, valor):
        try:
            float_valor = float(valor)
            return float_valor >= 0
        except ValueError:
            return False

    def mostrar_mensaje_error(self, mensaje):
        tk.messagebox.showerror("Error", mensaje)