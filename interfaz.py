import os
import math
import tkinter as tk
import customtkinter as ctk
from tkinter import messagebox

from estadistica import (
    analizar_datos,
    calcular_covarianza,
    calcular_correlacion,
    matriz_correlacion,
    ajuste_lineal,
    ajuste_cuadratico,
    ajuste_exponencial,
    predecir_valor
)

from graficas import (
    histograma,
    caja_bigotes,
    dispersion,
    ajuste_curva
)


# DOCUMENTO DEL PROYECTO

CARPETA_PROGRAMA = os.path.dirname(os.path.abspath(__file__))

RUTA_DOCUMENTO_PROYECTO = os.path.join(
    CARPETA_PROGRAMA,
    "proyecto.pdf"
)


# CONFIGURACIÓN VISUAL

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

FONDO = "#F4F6FA"
BLANCO = "#FFFFFF"
AZUL_OSCURO = "#172B4D"
AZUL = "#3478D4"
TEXTO = "#263449"
GRIS = "#778397"
BORDE = "#E4E9F1"
VERDE = "#168B70"


class AplicacionEstadistica:

    def __init__(self, ventana):

        self.ventana = ventana
        self.ventana.title("Estadística Descriptiva")
        self.ventana.geometry("1250x850")
        self.ventana.minsize(1050, 700)
        self.ventana.configure(fg_color=FONDO)

        self.grafica_actual = None
        self.tarjetas_resultados = {}
        self.ultimo_ajuste = None

        self.boton_menu_activo = None

        self.crear_interfaz()

    # INTERFAZ PRINCIPAL

    def crear_interfaz(self):

        self.sidebar = ctk.CTkFrame(
            self.ventana,
            width=235,
            corner_radius=0,
            fg_color=AZUL_OSCURO
        )

        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.menu_scroll = ctk.CTkScrollableFrame(
            self.sidebar,
            width=215,
            fg_color=AZUL_OSCURO,
            corner_radius=0,
            scrollbar_button_color="#435675",
            scrollbar_button_hover_color="#AFC4E3"
        )

        self.menu_scroll.pack(fill="both", expand=True)

        self.crear_sidebar()

        ctk.CTkLabel(
            self.sidebar,
            text="PROYECTO FINAL\nEstadística descriptiva",
            font=("Segoe UI", 10),
            text_color="#AFC4E3",
            justify="left"
        ).pack(
            side="bottom",
            anchor="w",
            padx=20,
            pady=15
        )

        self.contenido = ctk.CTkScrollableFrame(
            self.ventana,
            fg_color=FONDO,
            corner_radius=0
        )

        self.contenido.pack(
            side="right",
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        self.crear_encabezado()
        self.crear_entrada()
        self.crear_tarjetas()
        self.crear_panel_formula()
        self.crear_resultados()
        self.crear_graficas()
        self.crear_prediccion()
        self.crear_documento_proyecto()

        self.analizar()

    # MENÚ LATERAL

    def crear_sidebar(self):

        ctk.CTkLabel(
            self.menu_scroll,
            text="ESTADÍSTICA",
            font=("Segoe UI", 23, "bold"),
            text_color=BLANCO
        ).pack(
            anchor="w",
            padx=18,
            pady=(25, 25)
        )

        self.titulo_menu("GENERAL")

        opciones = [
            ("Resumen general", self.analizar),
            ("Histograma", self.mostrar_histograma),
            ("Caja y bigotes", self.mostrar_caja),
            ("Gráfica de dispersión", self.mostrar_dispersion),
            ("Correlación", self.mostrar_correlacion),
            ("Matriz de correlación", self.mostrar_matriz_correlacion)
        ]

        for nombre, funcion in opciones:
            self.crear_boton_menu(nombre, funcion)

        self.separador_menu()

        self.titulo_menu("AJUSTE DE CURVAS")

        self.crear_boton_menu(
            "Ajuste lineal",
            lambda: self.mostrar_ajuste("lineal")
        )

        self.crear_boton_menu(
            "Ajuste cuadrático",
            lambda: self.mostrar_ajuste("cuadratico")
        )

        self.crear_boton_menu(
            "Ajuste exponencial",
            lambda: self.mostrar_ajuste("exponencial")
        )

        self.separador_menu()

        self.titulo_menu("FÓRMULAS Y PROCEDIMIENTOS")

        formulas = [
            ("Media", "media"),
            ("Mediana", "mediana"),
            ("Moda", "moda"),
            ("Varianza", "varianza"),
            ("Desviación estándar", "desviacion"),
            ("Rango", "rango"),
            ("Cuartiles", "cuartiles"),
            ("Deciles", "deciles"),
            ("Percentiles", "percentiles"),
            ("Covarianza", "covarianza"),
            ("Correlación", "correlacion"),
            ("Matriz de correlación", "matriz"),
            ("Fórmula ajuste lineal", "lineal"),
            ("Fórmula ajuste cuadrático", "cuadratico"),
            ("Fórmula ajuste exponencial", "exponencial"),
            ("Predicción", "prediccion"),
            ("Fórmula histograma", "histograma"),
            ("Fórmula caja y bigotes", "caja"),
            ("Fórmula dispersión", "dispersion")
        ]

        for nombre, clave in formulas:
            self.crear_boton_menu(
                nombre,
                lambda c=clave: self.mostrar_formula(c)
            )

        self.separador_menu()

        self.titulo_menu("PROYECTO")

        self.crear_boton_menu(
            "Documento del proyecto",
            self.mostrar_documento_predeterminado
        )

        self.crear_boton_menu(
            "Limpiar datos",
            self.limpiar
        )

    def titulo_menu(self, texto):

        ctk.CTkLabel(
            self.menu_scroll,
            text=texto,
            font=("Segoe UI", 10, "bold"),
            text_color="#AFC4E3"
        ).pack(
            anchor="w",
            padx=18,
            pady=(15, 7)
        )

    def separador_menu(self):

        ctk.CTkFrame(
            self.menu_scroll,
            height=1,
            fg_color="#435675"
        ).pack(
            fill="x",
            padx=17,
            pady=10
        )

    def crear_boton_menu(self, texto, funcion):

        boton = ctk.CTkButton(
            self.menu_scroll,
            text=texto,
            command=lambda: self.seleccionar_boton_menu(boton, funcion),
            anchor="w",
            height=37,
            corner_radius=8,
            fg_color="transparent",
            hover_color="#2B4265",
            text_color="#E5EDF8",
            font=("Segoe UI", 11),
            border_spacing=10
        )

        boton.pack(
            fill="x",
            padx=9,
            pady=2
        )

        return boton


    def seleccionar_boton_menu(self, boton, funcion):

        # Regresar el botón anterior a su color normal
        if self.boton_menu_activo is not None:

            self.boton_menu_activo.configure(
                fg_color="transparent",
                hover_color="#2B4265"
            )

        # Resaltar el botón seleccionado
        boton.configure(
            fg_color="#3478D4",
            hover_color="#2868B8"
        )

        # Guardar el botón seleccionado
        self.boton_menu_activo = boton

        # Ejecutar la función correspondiente
        funcion()

    # ENCABEZADO

    def crear_encabezado(self):

        encabezado = ctk.CTkFrame(
            self.contenido,
            fg_color="transparent"
        )

        encabezado.pack(
            fill="x",
            pady=(5, 20)
        )

        ctk.CTkLabel(
            encabezado,
            text="Panel de análisis",
            font=("Segoe UI", 28, "bold"),
            text_color=TEXTO
        ).pack(anchor="w")

        ctk.CTkLabel(
            encabezado,
            text="Analiza tus datos estadísticos.",
            font=("Segoe UI", 13),
            text_color=GRIS
        ).pack(
            anchor="w",
            pady=(4, 0)
        )

    # ENTRADA DE DATOS

    def crear_entrada(self):

        tarjeta = self.crear_tarjeta(self.contenido)

        ctk.CTkLabel(
            tarjeta,
            text="Configuración de datos",
            font=("Segoe UI", 17, "bold"),
            text_color=TEXTO
        ).pack(
            anchor="w",
            padx=22,
            pady=(18, 3)
        )

        ctk.CTkLabel(
            tarjeta,
            text="Introduce los valores separados por comas.",
            font=("Segoe UI", 11),
            text_color=GRIS
        ).pack(
            anchor="w",
            padx=22,
            pady=(0, 15)
        )

        campos = ctk.CTkFrame(
            tarjeta,
            fg_color="transparent"
        )

        campos.pack(fill="x", padx=22)
        campos.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(
            campos,
            text="PRIMERA VARIABLE (X)",
            font=("Segoe UI", 10, "bold"),
            text_color=GRIS
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=(0, 10)
        )

        ctk.CTkLabel(
            campos,
            text="SEGUNDA VARIABLE (Y)",
            font=("Segoe UI", 10, "bold"),
            text_color=GRIS
        ).grid(
            row=0,
            column=1,
            sticky="w",
            padx=(10, 0)
        )

        self.entrada = ctk.CTkEntry(
            campos,
            height=42,
            corner_radius=8,
            border_color=BORDE,
            fg_color="#F8FAFD",
            text_color=TEXTO,
            font=("Segoe UI", 12),
            placeholder_text="Ej. 10, 20, 30, 40"
        )

        self.entrada.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=(0, 10),
            pady=(7, 18)
        )

        self.entrada.insert(
            0,
            "10, 20, 20, 30, 40, 50, 60, 70"
        )

        self.entrada_y = ctk.CTkEntry(
            campos,
            height=42,
            corner_radius=8,
            border_color=BORDE,
            fg_color="#F8FAFD",
            text_color=TEXTO,
            font=("Segoe UI", 12),
            placeholder_text="Ej. 12, 18, 22, 29"
        )

        self.entrada_y.grid(
            row=1,
            column=1,
            sticky="ew",
            padx=(10, 0),
            pady=(7, 18)
        )

        self.entrada_y.insert(
            0,
            "12, 18, 22, 29, 35, 48, 55, 68"
        )

        ctk.CTkButton(
            tarjeta,
            text="▶  EJECUTAR ANÁLISIS",
            command=self.analizar,
            height=45,
            corner_radius=9,
            fg_color=AZUL,
            hover_color="#245FAE",
            font=("Segoe UI", 13, "bold")
        ).pack(
            fill="x",
            padx=22,
            pady=(0, 20)
        )

    # TARJETAS DE INDICADORES

    def crear_tarjetas(self):

        ctk.CTkLabel(
            self.contenido,
            text="Indicadores principales",
            font=("Segoe UI", 18, "bold"),
            text_color=TEXTO
        ).pack(
            anchor="w",
            pady=(5, 12)
        )

        contenedor = ctk.CTkFrame(
            self.contenido,
            fg_color="transparent"
        )

        contenedor.pack(
            fill="x",
            pady=(0, 18)
        )

        for columna in range(4):
            contenedor.grid_columnconfigure(
                columna,
                weight=1
            )

        indicadores = [
            ("MEDIA", "media"),
            ("MEDIANA", "mediana"),
            ("MODA", "moda"),
            ("DESV. ESTÁNDAR", "desviacion")
        ]

        for columna, (titulo, clave) in enumerate(indicadores):

            tarjeta = ctk.CTkFrame(
                contenedor,
                fg_color=BLANCO,
                corner_radius=12,
                border_width=1,
                border_color=BORDE,
                height=135
            )

            tarjeta.grid(
                row=0,
                column=columna,
                sticky="nsew",
                padx=5
            )

            tarjeta.grid_propagate(False)

            ctk.CTkLabel(
                tarjeta,
                text=titulo,
                font=("Segoe UI", 10, "bold"),
                text_color=GRIS
            ).pack(
                anchor="w",
                padx=13,
                pady=(12, 4)
            )

            valor = ctk.CTkLabel(
                tarjeta,
                text="--",
                font=("Segoe UI", 18, "bold"),
                text_color=AZUL_OSCURO
            )

            valor.pack(
                anchor="w",
                padx=13
            )

            self.tarjetas_resultados[clave] = valor

            ctk.CTkButton(
                tarjeta,
                text="Ver fórmula",
                command=lambda c=clave: self.mostrar_formula(c),
                height=25,
                width=95,
                corner_radius=6,
                fg_color="#EAF2FC",
                hover_color="#D6E6FA",
                text_color=AZUL,
                font=("Segoe UI", 10, "bold")
            ).pack(
                anchor="w",
                padx=12,
                pady=(5, 7)
            )

    # PANEL DE FÓRMULAS

    def crear_panel_formula(self):

        tarjeta = self.crear_tarjeta(self.contenido)

        ctk.CTkLabel(
            tarjeta,
            text="Fórmulas y procedimientos",
            font=("Segoe UI", 19, "bold"),
            text_color=TEXTO
        ).pack(
            anchor="w",
            padx=20,
            pady=(17, 5)
        )

        ctk.CTkLabel(
            tarjeta,
            text="Consulta la fórmula, explicación, sustitución y resultado.",
            font=("Segoe UI", 11),
            text_color=GRIS
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 12)
        )

        self.texto_formula = ctk.CTkTextbox(
            tarjeta,
            height=260,
            corner_radius=8,
            fg_color="#FAFBFD",
            text_color=TEXTO,
            font=("Consolas", 11),
            border_width=1,
            border_color=BORDE
        )

        self.texto_formula.pack(
            fill="x",
            padx=16,
            pady=(0, 16)
        )

        self.escribir_formula(
            "Selecciona una fórmula en el menú lateral "
            "o pulsa el botón Ver fórmula de los indicadores."
        )

    def escribir_formula(self, texto):

        self.texto_formula.configure(state="normal")
        self.texto_formula.delete("1.0", "end")
        self.texto_formula.insert("end", texto)
        self.texto_formula.configure(state="disabled")

    def mostrar_formula(self, clave):

        try:

            lineas = []

            def agregar(titulo, contenido):
                lineas.extend([
                    titulo,
                    "=" * 52,
                    contenido,
                    ""
                ])

            claves_una_variable = {
                "media", "mediana", "moda", "varianza",
                "desviacion", "rango", "cuartiles",
                "deciles", "percentiles", "histograma", "caja"
            }

            if clave in claves_una_variable:

                x = self.obtener_datos(self.entrada)
                r = analizar_datos(x)
                n = len(x)
                media = r["Media"]
                ordenados = sorted(x)

            if clave == "media":

                agregar(
                    "MEDIA ARITMÉTICA",
                    "Fórmula: x̄ = Σxi / n\n"
                    "xi = cada dato; n = cantidad de datos.\n\n"
                    f"Suma de los datos = {sum(x):.4f}\n"
                    f"Cantidad de datos = {n}\n"
                    f"Sustitución: {sum(x):.4f} / {n}\n"
                    f"Resultado: {r['Media']:.4f}"
                )

            elif clave == "mediana":

                agregar(
                    "MEDIANA",
                    "Primero se ordenan los datos.\n"
                    "Si n es impar, se toma el valor central.\n"
                    "Si n es par, se promedian los dos valores centrales.\n\n"
                    f"Datos ordenados: {ordenados}\n"
                    f"Cantidad de datos: {n}\n"
                    f"Resultado: {r['Mediana']:.4f}"
                )

            elif clave == "moda":

                agregar(
                    "MODA",
                    "La moda es el dato que aparece con mayor frecuencia.\n\n"
                    f"Datos: {x}\n"
                    f"Moda: {r['Moda']}\n\n"
                    "Puede existir una moda, varias modas o no existir "
                    "una moda única."
                )

            elif clave == "varianza":

                suma = sum((v - media) ** 2 for v in x)

                agregar(
                    "VARIANZA",
                    "Poblacional: σ² = Σ(xi - μ)² / N\n"
                    "Muestral: s² = Σ(xi - x̄)² / (n - 1)\n\n"
                    f"Media = {media:.4f}\n"
                    f"Suma de cuadrados = {suma:.4f}\n"
                    f"Varianza poblacional = "
                    f"{r['Varianza poblacional']:.4f}\n"
                    f"Varianza muestral = {r['Varianza muestral']:.4f}"
                )

            elif clave == "desviacion":

                agregar(
                    "DESVIACIÓN ESTÁNDAR",
                    "Poblacional: σ = √[Σ(xi - μ)² / N]\n"
                    "Muestral: s = √[Σ(xi - x̄)² / (n - 1)]\n\n"
                    "Mide qué tan dispersos están los datos respecto a la media.\n\n"
                    f"Desviación poblacional = "
                    f"{r['Desviación estándar poblacional']:.4f}\n"
                    f"Desviación muestral = "
                    f"{r['Desviación estándar muestral']:.4f}"
                )

            elif clave == "rango":

                agregar(
                    "RANGO",
                    "Fórmula: R = Máximo - Mínimo\n\n"
                    f"Sustitución: {r['Máximo']} - {r['Mínimo']}\n"
                    f"Resultado: {r['Rango']:.4f}"
                )

            elif clave == "cuartiles":

                q = r["Cuartiles"]

                agregar(
                    "CUARTILES",
                    "Los cuartiles dividen los datos ordenados en cuatro partes.\n"
                    "Q1 = P25; Q2 = P50; Q3 = P75.\n\n"
                    f"Q1 = {q['Q1']:.4f}\n"
                    f"Q2 = {q['Q2']:.4f}\n"
                    f"Q3 = {q['Q3']:.4f}"
                )

            elif clave == "deciles":

                agregar(
                    "DECILES",
                    "Los deciles dividen los datos en diez partes.\n"
                    "Dk = P(10 × k).\n\n" +
                    "\n".join(
                        f"{nombre} = {valor:.4f}"
                        for nombre, valor in r["Deciles"].items()
                    )
                )

            elif clave == "percentiles":

                agregar(
                    "PERCENTILES",
                    "Posición interpolada: h = (n - 1) × p / 100\n"
                    "p representa el porcentaje buscado.\n\n" +
                    "\n".join(
                        f"{nombre} = {valor:.4f}"
                        for nombre, valor in r["Percentiles"].items()
                    )
                )

            elif clave in ("covarianza", "correlacion", "matriz"):

                x, y = self.obtener_dos_variables()

                cov = calcular_covarianza(x, y)
                corr = calcular_correlacion(x, y)

                if clave == "covarianza":

                    agregar(
                        "COVARIANZA",
                        "Fórmula: Sxy = Σ[(xi - x̄)(yi - ȳ)] / (n - 1)\n\n"
                        "Mide cómo varían conjuntamente las dos variables.\n\n"
                        f"Cantidad de pares: {len(x)}\n"
                        f"Covarianza: {cov:.4f}"
                    )

                elif clave == "correlacion":

                    agregar(
                        "CORRELACIÓN",
                        "Fórmula: r = Sxy / (Sx × Sy)\n\n"
                        "Mide la intensidad y dirección de la relación lineal.\n\n"
                        f"Covarianza: {cov:.4f}\n"
                        f"Coeficiente de correlación: {corr:.4f}"
                    )

                else:

                    agregar(
                        "MATRIZ DE CORRELACIÓN",
                        "La diagonal principal contiene valores iguales a 1.\n\n"
                        f"             X          Y\n"
                        f"X       1.0000    {corr:.4f}\n"
                        f"Y       {corr:.4f}    1.0000"
                    )

            elif clave in ("lineal", "cuadratico", "exponencial"):

                x, y = self.obtener_dos_variables()

                funciones = {
                    "lineal": ajuste_lineal,
                    "cuadratico": ajuste_cuadratico,
                    "exponencial": ajuste_exponencial
                }

                resultado = funciones[clave](x, y)

                formulas = {
                    "lineal": "y = mx + b",
                    "cuadratico": "y = ax² + bx + c",
                    "exponencial": "y = a · e^(bx)"
                }

                agregar(
                    "AJUSTE " + resultado["modelo"].upper(),
                    f"Modelo matemático: {formulas[clave]}\n\n"
                    f"Ecuación calculada:\n{resultado['ecuacion']}\n\n"
                    f"Coeficiente de determinación R²: "
                    f"{resultado['r2']:.6f}\n\n"
                    "R² indica qué tan bien representa el modelo los datos."
                )

            elif clave == "prediccion":

                if self.ultimo_ajuste is None:

                    agregar(
                        "PREDICCIÓN",
                        "Primero selecciona un ajuste lineal, cuadrático "
                        "o exponencial en el menú lateral.\n\n"
                        "Después introduce un valor de X en el apartado "
                        "de predicción para calcular Y."
                    )

                else:

                    tipo, resultado = self.ultimo_ajuste

                    agregar(
                        "PREDICCIÓN",
                        f"Modelo: {resultado['modelo']}\n"
                        f"Ecuación: {resultado['ecuacion']}\n\n"
                        "Se sustituye el valor de X en la ecuación "
                        "del modelo para obtener Y."
                    )

            elif clave == "histograma":

                agregar(
                    "HISTOGRAMA",
                    "Representa la distribución de frecuencias.\n\n"
                    "Los datos se agrupan en intervalos.\n"
                    "La altura de cada barra representa la frecuencia.\n\n"
                    f"Cantidad de datos: {n}\n"
                    f"Intervalos aproximados: {max(1, round(n ** 0.5))}"
                )

            elif clave == "caja":

                q = r["Cuartiles"]

                agregar(
                    "CAJA Y BIGOTES",
                    "Resume los datos mediante cinco valores:\n\n"
                    f"Mínimo: {r['Mínimo']}\n"
                    f"Q1: {q['Q1']:.4f}\n"
                    f"Mediana: {r['Mediana']:.4f}\n"
                    f"Q3: {q['Q3']:.4f}\n"
                    f"Máximo: {r['Máximo']}\n\n"
                    "Nota: los cuartiles mostrados corresponden al cálculo "
                    "de analizar_datos. La gráfica usa el método definido "
                    "en graficas.py."
                )

            elif clave == "dispersion":

                x, y = self.obtener_dos_variables()

                agregar(
                    "GRÁFICA DE DISPERSIÓN",
                    "Cada punto representa un par de observaciones (xi, yi).\n\n"
                    f"Cantidad de pares: {len(x)}\n"
                    f"Pares: {list(zip(x, y))}"
                )

            else:

                raise ValueError("La fórmula solicitada no existe.")

            self.escribir_formula("\n".join(lineas))

            self.estado.configure(
                text="Fórmula y procedimiento mostrados",
                text_color=VERDE
            )

        except Exception as error:

            messagebox.showerror(
                "Error al mostrar fórmula",
                str(error)
            )

    # RESULTADOS COMPLETOS

    def crear_resultados(self):

        tarjeta = self.crear_tarjeta(self.contenido)

        ctk.CTkLabel(
            tarjeta,
            text="Resultados estadísticos completos",
            font=("Segoe UI", 17, "bold"),
            text_color=TEXTO
        ).pack(
            anchor="w",
            padx=20,
            pady=(16, 10)
        )

        self.resultados = ctk.CTkTextbox(
            tarjeta,
            height=210,
            corner_radius=8,
            fg_color="#FAFBFD",
            text_color=TEXTO,
            font=("Consolas", 11),
            border_width=1,
            border_color=BORDE
        )

        self.resultados.pack(
            fill="x",
            padx=16,
            pady=(0, 16)
        )

    # GRÁFICAS

    def crear_graficas(self):

        tarjeta = self.crear_tarjeta(self.contenido)

        ctk.CTkLabel(
            tarjeta,
            text="Visualización de datos",
            font=("Segoe UI", 17, "bold"),
            text_color=TEXTO
        ).pack(
            anchor="w",
            padx=20,
            pady=(16, 4)
        )

        ctk.CTkLabel(
            tarjeta,
            text="Selecciona una gráfica en el menú lateral.",
            font=("Segoe UI", 11),
            text_color=GRIS
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 10)
        )

        self.canvas = tk.Canvas(
            tarjeta,
            width=760,
            height=260,
            bg=BLANCO,
            highlightthickness=0
        )

        self.canvas.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

        self.estado = ctk.CTkLabel(
            self.contenido,
            text="Sistema listo",
            font=("Segoe UI", 10),
            text_color=VERDE
        )

        self.estado.pack(
            anchor="w",
            pady=(0, 15)
        )

    # PREDICCIÓN

    def crear_prediccion(self):

        tarjeta = self.crear_tarjeta(self.contenido)

        ctk.CTkLabel(
            tarjeta,
            text="Predicción de valores",
            font=("Segoe UI", 17, "bold"),
            text_color=TEXTO
        ).pack(
            anchor="w",
            padx=20,
            pady=(16, 5)
        )

        ctk.CTkLabel(
            tarjeta,
            text="Introduce un valor de X para estimar el valor correspondiente de Y.",
            font=("Segoe UI", 11),
            text_color=GRIS
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 12)
        )

        self.entrada_prediccion = ctk.CTkEntry(
            tarjeta,
            height=42,
            corner_radius=8,
            border_color=BORDE,
            fg_color="#F8FAFD",
            text_color=TEXTO,
            font=("Segoe UI", 12),
            placeholder_text="Ej. 80"
        )

        self.entrada_prediccion.pack(
            fill="x",
            padx=20,
            pady=(0, 12)
        )

        ctk.CTkButton(
            tarjeta,
            text="CALCULAR PREDICCIÓN",
            command=self.realizar_prediccion,
            height=43,
            corner_radius=9,
            fg_color=AZUL,
            hover_color="#245FAE",
            font=("Segoe UI", 12, "bold")
        ).pack(
            fill="x",
            padx=20,
            pady=(0, 12)
        )

        self.etiqueta_prediccion = ctk.CTkLabel(
            tarjeta,
            text="Y estimada: --",
            font=("Segoe UI", 17, "bold"),
            text_color=VERDE
        )

        self.etiqueta_prediccion.pack(
            anchor="w",
            padx=20,
            pady=(0, 18)
        )

    # DOCUMENTO DEL PROYECTO
    # APERTURA EN VENTANA EXTERNA

    def crear_documento_proyecto(self):

        tarjeta = self.crear_tarjeta(self.contenido)

        ctk.CTkLabel(
            tarjeta,
            text="Documento del proyecto",
            font=("Segoe UI", 17, "bold"),
            text_color=TEXTO
        ).pack(
            anchor="w",
            padx=20,
            pady=(16, 5)
        )

        ctk.CTkLabel(
            tarjeta,
            text=(
                "Abre el documento PDF del proyecto "
                "en una ventana externa."
            ),
            font=("Segoe UI", 11),
            text_color=GRIS
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 12)
        )

        self.etiqueta_documento = ctk.CTkLabel(
            tarjeta,
            text="Documento preparado para abrir.",
            font=("Segoe UI", 12),
            text_color=GRIS
        )

        self.etiqueta_documento.pack(
            anchor="w",
            padx=20,
            pady=(0, 12)
        )

        ctk.CTkButton(
            tarjeta,
            text="📄  ABRIR DOCUMENTO DEL PROYECTO",
            command=self.mostrar_documento_predeterminado,
            height=45,
            corner_radius=9,
            fg_color=AZUL,
            hover_color="#245FAE",
            font=("Segoe UI", 12, "bold")
        ).pack(
            fill="x",
            padx=20,
            pady=(0, 18)
        )

    def mostrar_documento_predeterminado(self):

        ruta = os.path.abspath(RUTA_DOCUMENTO_PROYECTO)

        if not os.path.isfile(ruta):

            messagebox.showwarning(
                "Documento no encontrado",
                f"No se encontró el archivo PDF:\n\n{ruta}\n\n"
                "Coloca el archivo proyecto.pdf junto a interfaz.py."
            )

            return

        try:

            os.startfile(ruta)

            self.etiqueta_documento.configure(
                text="Documento abierto en el visor externo.",
                text_color=VERDE
            )

            self.estado.configure(
                text="Documento del proyecto abierto correctamente",
                text_color=VERDE
            )

        except Exception as error:

            messagebox.showerror(
                "Error al abrir el documento",
                f"No fue posible abrir el PDF.\n\n{error}"
            )

    # FUNCIONES AUXILIARES

    def crear_tarjeta(self, padre):

        tarjeta = ctk.CTkFrame(
            padre,
            fg_color=BLANCO,
            corner_radius=12,
            border_width=1,
            border_color=BORDE
        )

        tarjeta.pack(
            fill="x",
            pady=(0, 18)
        )

        return tarjeta

    def obtener_datos(self, entrada):

        texto = entrada.get().replace(";", ",")

        try:

            datos = [
                float(numero.strip())
                for numero in texto.split(",")
                if numero.strip()
            ]

        except ValueError:

            raise ValueError(
                "Revisa los datos. Introduce números separados por comas."
            )

        if not datos:
            raise ValueError("Introduce al menos un número.")

        if not all(math.isfinite(valor) for valor in datos):
            raise ValueError("Los datos deben ser números finitos.")

        return datos

    def obtener_dos_variables(self):

        x = self.obtener_datos(self.entrada)
        y = self.obtener_datos(self.entrada_y)

        if len(x) != len(y):

            raise ValueError(
                "Las dos variables deben tener la misma cantidad de datos."
            )

        if len(x) < 2:

            raise ValueError(
                "Se necesitan al menos dos pares de datos."
            )

        return x, y

    # ANÁLISIS GENERAL

    def analizar(self):

        try:

            datos = self.obtener_datos(self.entrada)
            resultado = analizar_datos(datos)

            self.tarjetas_resultados["media"].configure(
                text=f"{resultado['Media']:.3f}"
            )

            self.tarjetas_resultados["mediana"].configure(
                text=f"{resultado['Mediana']:.3f}"
            )

            moda = resultado["Moda"]

            self.tarjetas_resultados["moda"].configure(
                text=", ".join(map(str, moda))
            )

            self.tarjetas_resultados["desviacion"].configure(
                text=f"{resultado['Desviación estándar poblacional']:.3f}"
            )

            self.resultados.delete("1.0", "end")

            self.resultados.insert(
                "end",
                "RESUMEN DEL ANÁLISIS\n"
                "----------------------------------------\n\n"
            )

            for concepto, valor in resultado.items():

                self.resultados.insert(
                    "end",
                    f"{concepto}: {valor}\n\n"
                )

            if self.grafica_actual == "histograma":

                histograma(self.canvas, datos)

            elif self.grafica_actual == "caja":

                caja_bigotes(self.canvas, datos)

            elif self.grafica_actual == "dispersion":

                x, y = self.obtener_dos_variables()
                dispersion(self.canvas, x, y)

            elif self.grafica_actual == "ajuste" and self.ultimo_ajuste:

                x, y = self.obtener_dos_variables()

                tipo, _ = self.ultimo_ajuste

                funciones = {
                    "lineal": ajuste_lineal,
                    "cuadratico": ajuste_cuadratico,
                    "exponencial": ajuste_exponencial
                }

                resultado_ajuste = funciones[tipo](x, y)

                self.ultimo_ajuste = (
                    tipo,
                    resultado_ajuste
                )

                ajuste_curva(
                    self.canvas,
                    x,
                    y,
                    resultado_ajuste
                )

            self.estado.configure(
                text="✓ Análisis actualizado correctamente",
                text_color=VERDE
            )

        except Exception as error:

            messagebox.showerror(
                "Error de análisis",
                str(error)
            )

            self.estado.configure(
                text="Error al procesar los datos",
                text_color="#D94848"
            )

    # HISTOGRAMA

    def mostrar_histograma(self):

        try:

            datos = self.obtener_datos(self.entrada)

            histograma(
                self.canvas,
                datos
            )

            self.grafica_actual = "histograma"
            self.ultimo_ajuste = None

            self.estado.configure(
                text="Visualizando histograma",
                text_color=AZUL
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # CAJA Y BIGOTES

    def mostrar_caja(self):

        try:

            datos = self.obtener_datos(self.entrada)

            caja_bigotes(
                self.canvas,
                datos
            )

            self.grafica_actual = "caja"
            self.ultimo_ajuste = None

            self.estado.configure(
                text="Visualizando diagrama de caja y bigotes",
                text_color=AZUL
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # DISPERSIÓN

    def mostrar_dispersion(self):

        try:

            x, y = self.obtener_dos_variables()

            dispersion(
                self.canvas,
                x,
                y
            )

            self.grafica_actual = "dispersion"
            self.ultimo_ajuste = None

            self.estado.configure(
                text="Visualizando gráfica de dispersión",
                text_color=AZUL
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # CORRELACIÓN

    def mostrar_correlacion(self):

        try:

            x, y = self.obtener_dos_variables()

            cov = calcular_covarianza(x, y)
            corr = calcular_correlacion(x, y)

            if corr > 0:

                interpretacion = "Correlación positiva"

            elif corr < 0:

                interpretacion = "Correlación negativa"

            else:

                interpretacion = "Sin correlación lineal"

            self.resultados.delete("1.0", "end")

            self.resultados.insert(
                "end",
                "ANÁLISIS DE DOS VARIABLES\n"
                "----------------------------------------\n\n"
                f"Cantidad de pares: {len(x)}\n\n"
                f"Covarianza: {cov:.4f}\n\n"
                f"Coeficiente de correlación: {corr:.4f}\n\n"
                f"Interpretación: {interpretacion}"
            )

            self.estado.configure(
                text="Análisis de correlación completado",
                text_color=VERDE
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # MATRIZ DE CORRELACIÓN

    def mostrar_matriz_correlacion(self):

        try:

            x, y = self.obtener_dos_variables()

            matriz = matriz_correlacion({
                "X": x,
                "Y": y
            })

            self.resultados.delete("1.0", "end")

            self.resultados.insert(
                "end",
                "MATRIZ DE CORRELACIÓN\n"
                "----------------------------------------\n\n"
                f"{'VARIABLE':<15}{'X':>12}{'Y':>12}\n"
                + "-" * 39 + "\n"
            )

            for nombre in ("X", "Y"):

                self.resultados.insert(
                    "end",
                    f"{nombre:<15}"
                    f"{matriz[nombre]['X']:>12.4f}"
                    f"{matriz[nombre]['Y']:>12.4f}\n"
                )

            correlacion = matriz["X"]["Y"]

            if correlacion >= 0.7:

                interpretacion = "Correlación positiva fuerte."

            elif correlacion >= 0.3:

                interpretacion = "Correlación positiva moderada."

            elif correlacion > 0:

                interpretacion = "Correlación positiva débil."

            elif correlacion <= -0.7:

                interpretacion = "Correlación negativa fuerte."

            elif correlacion <= -0.3:

                interpretacion = "Correlación negativa moderada."

            elif correlacion < 0:

                interpretacion = "Correlación negativa débil."

            else:

                interpretacion = "Sin correlación lineal."

            self.resultados.insert(
                "end",
                f"\nCoeficiente: {correlacion:.4f}\n"
                f"{interpretacion}"
            )

            self.estado.configure(
                text="Matriz de correlación calculada correctamente",
                text_color=VERDE
            )

        except Exception as error:

            messagebox.showerror(
                "Error de matriz de correlación",
                str(error)
            )

    # AJUSTES DE CURVAS

    def mostrar_ajuste(self, tipo):

        try:

            x, y = self.obtener_dos_variables()

            funciones = {
                "lineal": ajuste_lineal,
                "cuadratico": ajuste_cuadratico,
                "exponencial": ajuste_exponencial
            }

            if tipo not in funciones:

                raise ValueError(
                    "Tipo de ajuste desconocido."
                )

            resultado = funciones[tipo](x, y)

            self.grafica_actual = "ajuste"
            self.ultimo_ajuste = (tipo, resultado)

            self.etiqueta_prediccion.configure(
                text="Y estimada: --",
                text_color=VERDE
            )

            self.resultados.delete("1.0", "end")

            self.resultados.insert(
                "end",
                "AJUSTE DE CURVAS\n"
                "----------------------------------------\n\n"
                f"Modelo: {resultado['modelo']}\n\n"
                f"Ecuación:\n{resultado['ecuacion']}\n\n"
                f"Coeficiente de determinación R²: "
                f"{resultado['r2']:.6f}\n\n"
            )

            r2 = resultado["r2"]

            if r2 >= 0.90:

                interpretacion = "El ajuste representa muy bien los datos."

            elif r2 >= 0.70:

                interpretacion = "El ajuste representa razonablemente los datos."

            elif r2 >= 0.40:

                interpretacion = "El ajuste tiene capacidad explicativa moderada."

            else:

                interpretacion = "El ajuste representa débilmente los datos."

            self.resultados.insert(
                "end",
                "INTERPRETACIÓN DE R²\n"
                "----------------------------------------\n"
                f"{interpretacion}\n\n"
                "VALORES ESTIMADOS\n"
                "----------------------------------------\n"
            )

            for i, (real, estimado) in enumerate(
                zip(y, resultado["predicciones"]),
                start=1
            ):

                self.resultados.insert(
                    "end",
                    f"Dato {i}: Real = {real:.4f} | "
                    f"Estimado = {estimado:.4f}\n"
                )

            ajuste_curva(
                self.canvas,
                x,
                y,
                resultado
            )

            self.estado.configure(
                text=f"Ajuste {resultado['modelo']} calculado correctamente",
                text_color=VERDE
            )

        except Exception as error:

            messagebox.showerror(
                "Error en el ajuste",
                str(error)
            )

            self.estado.configure(
                text="Error al calcular el ajuste",
                text_color="#D94848"
            )

    # PREDICCIÓN

    def realizar_prediccion(self):

        try:

            if self.ultimo_ajuste is None:

                messagebox.showwarning(
                    "Sin modelo",
                    "Primero selecciona un ajuste de curva."
                )

                return

            texto = self.entrada_prediccion.get().strip()

            if not texto:

                messagebox.showwarning(
                    "Dato faltante",
                    "Introduce un valor para X."
                )

                return

            valor_x = float(texto)

            if not math.isfinite(valor_x):

                raise ValueError(
                    "Introduce un número finito."
                )

            _, resultado = self.ultimo_ajuste

            valor_y = predecir_valor(
                resultado,
                valor_x
            )

            self.etiqueta_prediccion.configure(
                text=f"Y estimada: {valor_y:.4f}",
                text_color=VERDE
            )

            self.estado.configure(
                text=f"Predicción calculada con el modelo {resultado['modelo']}",
                text_color=VERDE
            )

        except ValueError as error:

            messagebox.showerror(
                "Dato incorrecto",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "Error de predicción",
                str(error)
            )

    # LIMPIAR DATOS

    def limpiar(self):

        self.entrada.delete(0, "end")
        self.entrada_y.delete(0, "end")
        self.entrada_prediccion.delete(0, "end")

        self.resultados.delete("1.0", "end")
        self.canvas.delete("all")

        self.escribir_formula(
            "Selecciona una fórmula en el menú lateral "
            "para consultar su procedimiento."
        )

        self.grafica_actual = None
        self.ultimo_ajuste = None

        self.etiqueta_prediccion.configure(
            text="Y estimada: --"
        )

        for tarjeta in self.tarjetas_resultados.values():

            tarjeta.configure(text="--")

        self.estado.configure(
            text="Introduce nuevos datos para comenzar.",
            text_color=GRIS
        )
# INICIAR APLICACIÓN

def ejecutar():

    ventana = ctk.CTk()

    app = AplicacionEstadistica(ventana)

    # Cerrar la aplicación correctamente
    ventana.protocol(
        "WM_DELETE_WINDOW",
        ventana.destroy
    )

    ventana.mainloop()


if __name__ == "__main__":
    ejecutar()

