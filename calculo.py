from tkinter import *
import math
import tkinter as tk

class Calculo:
    @staticmethod
    def generar_reporte(ventana, datos_personales, plazo, objetivo, resumen_mes_por_mes, resultado):
        # Crear una nueva ventana para mostrar el reporte
        reporte_window = tk.Toplevel(ventana)
        reporte_window.title("Reporte del Plan de Ahorro")
        reporte_window.geometry("1300x1000")

        # Estilo de fuente para el reporte
        font_large = ("Verdana", 14)
        font_medium = ("Verdana", 12)

        # Crear etiquetas para los datos personales
        Label(reporte_window, text="Datos Personales", font=font_large).pack(pady=(10, 20))
        for label, value in datos_personales.items():
            Label(reporte_window, text=f"{label}: {value}", font=font_medium).pack()

        # Crear etiquetas para el plazo y el objetivo
        Label(reporte_window, text=f"Plazo seleccionado: {plazo}", font=font_medium).pack(pady=(20, 10))
        Label(reporte_window, text=f"Objetivo: {objetivo}", font=font_medium).pack()

        # Crear etiquetas para el resumen mes por mes
        Label(reporte_window, text="Resumen Mes por Mes", font=font_large).pack(pady=(20, 10))
        for mes, ahorro_mensual in resumen_mes_por_mes:
            Label(reporte_window, text=f"Mes {mes}: ${ahorro_mensual:.2f}", font=font_medium).pack()

        # Crear etiqueta para el resultado
        if resultado["exito"]:
            Label(reporte_window, text="¡Objetivo Alcanzado!", font=font_large, fg="green").pack(pady=(20, 10))
            Label(reporte_window, text=resultado["mensaje"], font=font_medium).pack()
        else:
            Label(reporte_window, text="Objetivo No Alcanzado", font=font_large, fg="red").pack(pady=(20, 10))
            Label(reporte_window, text=f"Aún te faltan ${resultado['faltante']:.2f} para alcanzar tu objetivo.", font=font_medium).pack()
            Label(reporte_window, text=resultado["recomendacion"], font=font_medium).pack()

    @staticmethod
    def calcular_plan_ahorro(ingresos, egresos, egresosh, plazo_seleccionado, objetivo):
        ingresos = float(ingresos)
        egresos = float(egresos)
        egresosh = float(egresosh)
        objetivo = float(objetivo)

        meses = {"Corto": 3, "Mediano": 6, "Largo": 12}
        ahorro_mensual_necesario = objetivo / meses[plazo_seleccionado]

        ahorro_total_necesario = objetivo
        ahorro_total_actual = 0

        faltante = 0
        recomendacion = ""

        resumen_mes_por_mes = []

        mes_alcanzado = None  # Variable para almacenar el mes en el que se alcanza el objetivo

        for mes in range(1, meses[plazo_seleccionado] + 1):
            ahorro_mensual_actual = ingresos - (egresos + egresosh)
            ahorro_total_actual += ahorro_mensual_actual

            resumen_mes_por_mes.append((mes, ahorro_total_actual))

            # Verificar si se ha alcanzado el objetivo en este mes
            if ahorro_total_actual >= objetivo and mes_alcanzado is None:
                mes_alcanzado = mes

        # Verificar si se ha alcanzado el objetivo al final del plazo
        if ahorro_total_actual >= objetivo:
            resultado = {
                "exito": True,
                "mensaje": f"¡Felicidades! Has alcanzado tu objetivo en el mes {mes_alcanzado}.",
                "resumen_mes_por_mes": resumen_mes_por_mes
            }
        else:
            faltante = objetivo - ahorro_total_actual
            meses_faltantes = math.ceil(faltante / ahorro_mensual_actual)

            if faltante <= 0:
                recomendacion = "¡Objetivo alcanzado!"
            elif faltante < ahorro_mensual_necesario:
                recomendacion = "Intenta reducir algunos gastos hormiga para acercarte a tu objetivo, estas muy cerca!!!."
            else:
                recomendacion = f"Si mantienes el mismo ritmo de ahorro, podrías alcanzar tu objetivo en aproximadamente {meses_faltantes} meses.\n\n" \
                                "Revisa tus patrones de gasto y busca oportunidades para ahorrar más. Aquí algunas sugerencias:\n\n" \
                                "\n" \
                                "1. Presupuesto Detallado: Haz un presupuesto detallado para identificar áreas donde puedas reducir gastos.\n" \
                                "\n" \
                                "2. Gastos Innecesarios: Elimina gastos innecesarios que no contribuyen significativamente a tu bienestar.\n" \
                                "\n" \
                                "3. Compras Inteligentes: Compara precios antes de realizar compras y busca ofertas para obtener mejores precios.\n" \
                                "\n" \
                                "4. Ahorro Automático: Configura un sistema de ahorro automático para que una parte de tus ingresos vaya directamente a tus ahorros.\n" \
                                "\n" \
                                "5. Revisión de Suscripciones: Analiza tus suscripciones mensuales y cancela aquellas que no utilices regularmente.\n" \
                                "\n" \
                                "6. Planificación de Comidas: Planifica tus comidas con anticipación y compra solo lo necesario para evitar desperdicios.\n" \
                                "\n" \
                                "7. Energía y Agua: Adopta prácticas que te ayuden a reducir el consumo de energía y agua en tu hogar."

            resultado = {
                "exito": False,
                "faltante": faltante,
                "recomendacion": recomendacion,
                "resumen_mes_por_mes": resumen_mes_por_mes
            }

        return resultado
