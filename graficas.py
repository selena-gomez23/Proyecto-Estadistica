def preparar_canvas(canvas, titulo):
    canvas.delete("all")

    ancho = max(canvas.winfo_width(), 700)
    alto = max(canvas.winfo_height(), 230)

    canvas.create_text(
        ancho / 2,
        18,
        text=titulo,
        fill="#172B4D",
        font=("Segoe UI", 13, "bold")
    )

    return ancho, alto


def histograma(canvas, datos):
    import math

    datos = [float(x) for x in datos]

    if not datos:
        raise ValueError("No hay datos para graficar.")

    ancho, alto = preparar_canvas(canvas, "Histograma de frecuencias")

    minimo = min(datos)
    maximo = max(datos)

    numero_intervalos = max(1, round(math.sqrt(len(datos))))

    if minimo == maximo:
        numero_intervalos = 1
        amplitud = 1
    else:
        amplitud = (maximo - minimo) / numero_intervalos

    frecuencias = [0] * numero_intervalos

    for valor in datos:
        indice = int((valor - minimo) / amplitud) if amplitud else 0
        indice = min(indice, numero_intervalos - 1)
        frecuencias[indice] += 1

    margen_izq = 55
    margen_der = 25
    margen_sup = 45
    margen_inf = 45

    espacio = ancho - margen_izq - margen_der
    zona_alta = alto - margen_sup - margen_inf

    max_frecuencia = max(frecuencias) or 1
    ancho_barra = espacio / numero_intervalos

    canvas.create_line(
        margen_izq,
        margen_sup,
        margen_izq,
        alto - margen_inf,
        fill="#778397",
        width=2
    )

    canvas.create_line(
        margen_izq,
        alto - margen_inf,
        ancho - margen_der,
        alto - margen_inf,
        fill="#778397",
        width=2
    )

    for i, frecuencia in enumerate(frecuencias):
        x1 = margen_izq + i * ancho_barra + 2
        x2 = margen_izq + (i + 1) * ancho_barra - 2

        altura = frecuencia / max_frecuencia * zona_alta
        y1 = alto - margen_inf - altura
        y2 = alto - margen_inf

        canvas.create_rectangle(
            x1, y1, x2, y2,
            fill="#3478D4",
            outline="#245FAE"
        )

        canvas.create_text(
            (x1 + x2) / 2,
            y1 - 10,
            text=str(frecuencia),
            fill="#263449",
            font=("Segoe UI", 9)
        )

        if minimo == maximo:
            etiqueta = f"{minimo:g}"
        else:
            inicio = minimo + i * amplitud
            final = inicio + amplitud
            etiqueta = f"{inicio:.1f}-{final:.1f}"

        canvas.create_text(
            (x1 + x2) / 2,
            alto - margen_inf + 15,
            text=etiqueta,
            fill="#263449",
            font=("Segoe UI", 8)
        )


def caja_bigotes(canvas, datos):
    from estadistica import percentil

    datos = sorted(float(x) for x in datos)

    if not datos:
        raise ValueError("No hay datos para graficar.")

    ancho, alto = preparar_canvas(canvas, "Diagrama de caja y bigotes")

    minimo = datos[0]
    maximo = datos[-1]

    q1 = percentil(datos, 25)
    mediana = percentil(datos, 50)
    q3 = percentil(datos, 75)

    margen = 65
    rango = maximo - minimo

    if rango == 0:
        rango = 1

    def convertir(valor):
        return margen + (valor - minimo) / rango * (ancho - 2 * margen)

    y = alto / 2 + 15
    x_min = convertir(minimo)
    x_q1 = convertir(q1)
    x_med = convertir(mediana)
    x_q3 = convertir(q3)
    x_max = convertir(maximo)

    canvas.create_line(
        x_min, y, x_max, y,
        fill="#3478D4",
        width=3
    )

    canvas.create_line(
        x_min, y - 13, x_min, y + 13,
        fill="#3478D4",
        width=2
    )

    canvas.create_line(
        x_max, y - 13, x_max, y + 13,
        fill="#3478D4",
        width=2
    )

    canvas.create_rectangle(
        x_q1, y - 28, x_q3, y + 28,
        fill="#DCEAFF",
        outline="#3478D4",
        width=2
    )

    canvas.create_line(
        x_med, y - 28, x_med, y + 28,
        fill="#172B4D",
        width=3
    )

    for valor, etiqueta in [
        (minimo, "Mín"),
        (q1, "Q1"),
        (mediana, "Mediana"),
        (q3, "Q3"),
        (maximo, "Máx")
    ]:
        canvas.create_text(
            convertir(valor),
            y + 48,
            text=f"{etiqueta}: {valor:g}",
            fill="#263449",
            font=("Segoe UI", 9)
        )


def dispersion(canvas, x, y):
    x = [float(v) for v in x]
    y = [float(v) for v in y]

    if len(x) != len(y) or not x:
        raise ValueError("Se necesitan pares de datos X y Y.")

    ancho, alto = preparar_canvas(canvas, "Gráfica de dispersión")

    margen_izq = 55
    margen_der = 25
    margen_sup = 45
    margen_inf = 40

    min_x, max_x = min(x), max(x)
    min_y, max_y = min(y), max(y)

    rango_x = max_x - min_x or 1
    rango_y = max_y - min_y or 1

    zona_x = ancho - margen_izq - margen_der
    zona_y = alto - margen_sup - margen_inf

    canvas.create_line(
        margen_izq,
        margen_sup,
        margen_izq,
        alto - margen_inf,
        fill="#778397",
        width=2
    )

    canvas.create_line(
        margen_izq,
        alto - margen_inf,
        ancho - margen_der,
        alto - margen_inf,
        fill="#778397",
        width=2
    )

    for xi, yi in zip(x, y):
        px = margen_izq + (xi - min_x) / rango_x * zona_x
        py = alto - margen_inf - (yi - min_y) / rango_y * zona_y

        canvas.create_oval(
            px - 5, py - 5, px + 5, py + 5,
            fill="#3478D4",
            outline="#245FAE"
        )

    canvas.create_text(
        ancho / 2,
        alto - 12,
        text="Variable X",
        fill="#263449",
        font=("Segoe UI", 9)
    )

    canvas.create_text(
        18,
        alto / 2,
        text="Y",
        fill="#263449",
        font=("Segoe UI", 9)
    )


def ajuste_curva(canvas, x, y, resultado):
    import math

    x = [float(v) for v in x]
    y = [float(v) for v in y]

    if len(x) != len(y) or not x:
        raise ValueError("Se necesitan pares de datos.")

    ancho, alto = preparar_canvas(
        canvas,
        f"Ajuste {resultado['modelo']}"
    )

    minimo_x, maximo_x = min(x), max(x)
    minimo_y, maximo_y = min(y), max(y)

    modelo = resultado["modelo"].lower()

    def evaluar(valor):
        if modelo == "lineal":
            return resultado["m"] * valor + resultado["b"]

        if modelo == "cuadrático":
            return (
                resultado["a"] * valor ** 2
                + resultado["b"] * valor
                + resultado["c"]
            )

        return resultado["a"] * math.exp(resultado["b"] * valor)

    puntos_curva = [
        evaluar(minimo_x + i * (maximo_x - minimo_x) / 100)
        for i in range(101)
    ]

    minimo_y = min(minimo_y, min(puntos_curva))
    maximo_y = max(maximo_y, max(puntos_curva))

    rango_x = maximo_x - minimo_x or 1
    rango_y = maximo_y - minimo_y or 1

    margen_izq = 55
    margen_der = 25
    margen_sup = 45
    margen_inf = 35

    zona_x = ancho - margen_izq - margen_der
    zona_y = alto - margen_sup - margen_inf

    def px(valor):
        return margen_izq + (valor - minimo_x) / rango_x * zona_x

    def py(valor):
        return alto - margen_inf - (valor - minimo_y) / rango_y * zona_y

    canvas.create_line(
        margen_izq, margen_sup,
        margen_izq, alto - margen_inf,
        fill="#778397", width=2
    )

    canvas.create_line(
        margen_izq, alto - margen_inf,
        ancho - margen_der, alto - margen_inf,
        fill="#778397", width=2
    )

    for xi, yi in zip(x, y):
        canvas.create_oval(
            px(xi) - 4, py(yi) - 4,
            px(xi) + 4, py(yi) + 4,
            fill="#3478D4",
            outline="#245FAE"
        )

    puntos = []

    for i in range(101):
        xi = minimo_x + i * rango_x / 100
        puntos.extend([px(xi), py(evaluar(xi))])

    if len(puntos) >= 4:
        canvas.create_line(
            *puntos,
            fill="#168B70",
            width=2,
            smooth=True
        )