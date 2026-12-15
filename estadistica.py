import math
from statistics import mean, median, multimode


def validar_datos(datos):
    valores = [float(x) for x in datos]

    if not valores:
        raise ValueError("No hay datos para analizar.")

    if not all(math.isfinite(x) for x in valores):
        raise ValueError("Todos los datos deben ser números finitos.")

    return valores


def percentil(datos, p):
    datos = sorted(validar_datos(datos))

    if not 0 <= p <= 100:
        raise ValueError("El percentil debe estar entre 0 y 100.")

    if len(datos) == 1:
        return datos[0]

    posicion = (len(datos) - 1) * p / 100
    inferior = math.floor(posicion)
    superior = math.ceil(posicion)

    if inferior == superior:
        return datos[inferior]

    fraccion = posicion - inferior

    return (
        datos[inferior] * (1 - fraccion)
        + datos[superior] * fraccion
    )


def analizar_datos(datos):
    datos = validar_datos(datos)

    n = len(datos)
    ordenados = sorted(datos)

    promedio = mean(datos)
    mediana_valor = median(datos)
    moda = multimode(datos)

    var_poblacional = sum(
        (x - promedio) ** 2 for x in datos
    ) / n

    var_muestral = (
        sum((x - promedio) ** 2 for x in datos) / (n - 1)
        if n > 1 else 0
    )

    desviacion_poblacional = math.sqrt(var_poblacional)
    desviacion_muestral = math.sqrt(var_muestral)

    cuartiles = {
        "Q1": percentil(datos, 25),
        "Q2": percentil(datos, 50),
        "Q3": percentil(datos, 75)
    }

    deciles = {
        f"D{k}": percentil(datos, k * 10)
        for k in range(1, 10)
    }

    percentiles = {
        f"P{p}": percentil(datos, p)
        for p in (10, 25, 50, 75, 90)
    }

    return {
        "Cantidad de datos": n,
        "Datos ordenados": ordenados,
        "Media": promedio,
        "Mediana": mediana_valor,
        "Moda": moda,
        "Varianza poblacional": var_poblacional,
        "Varianza muestral": var_muestral,
        "Desviación estándar poblacional": desviacion_poblacional,
        "Desviación estándar muestral": desviacion_muestral,
        "Mínimo": min(datos),
        "Máximo": max(datos),
        "Rango": max(datos) - min(datos),
        "Cuartiles": cuartiles,
        "Deciles": deciles,
        "Percentiles": percentiles
    }


def validar_dos_variables(x, y):
    x = validar_datos(x)
    y = validar_datos(y)

    if len(x) != len(y):
        raise ValueError(
            "X y Y deben tener la misma cantidad de datos."
        )

    if len(x) < 2:
        raise ValueError(
            "Se necesitan al menos dos pares de datos."
        )

    return x, y


def calcular_covarianza(x, y):
    x, y = validar_dos_variables(x, y)

    media_x = mean(x)
    media_y = mean(y)

    return sum(
        (xi - media_x) * (yi - media_y)
        for xi, yi in zip(x, y)
    ) / (len(x) - 1)


def calcular_correlacion(x, y):
    x, y = validar_dos_variables(x, y)

    sx = math.sqrt(
        sum((v - mean(x)) ** 2 for v in x) / (len(x) - 1)
    )

    sy = math.sqrt(
        sum((v - mean(y)) ** 2 for v in y) / (len(y) - 1)
    )

    if sx == 0 or sy == 0:
        raise ValueError(
            "No se puede calcular la correlación si una variable es constante."
        )

    cov = calcular_covarianza(x, y)

    return cov / (sx * sy)


def matriz_correlacion(datos):
    nombres = list(datos.keys())

    matriz = {}

    for nombre_x in nombres:
        matriz[nombre_x] = {}

        for nombre_y in nombres:
            matriz[nombre_x][nombre_y] = calcular_correlacion(
                datos[nombre_x],
                datos[nombre_y]
            )

    return matriz


def calcular_r2(reales, estimados):
    reales = validar_datos(reales)
    estimados = validar_datos(estimados)

    if len(reales) != len(estimados):
        raise ValueError("Las listas deben tener la misma longitud.")

    promedio = mean(reales)

    suma_total = sum((y - promedio) ** 2 for y in reales)
    suma_error = sum(
        (real - estimado) ** 2
        for real, estimado in zip(reales, estimados)
    )

    if suma_total == 0:
        return 1.0 if suma_error == 0 else 0.0

    return 1 - suma_error / suma_total


def ajuste_lineal(x, y):
    x, y = validar_dos_variables(x, y)

    media_x = mean(x)
    media_y = mean(y)

    denominador = sum((xi - media_x) ** 2 for xi in x)

    if denominador == 0:
        raise ValueError("No se puede ajustar una recta si todos los valores X son iguales.")

    m = sum(
        (xi - media_x) * (yi - media_y)
        for xi, yi in zip(x, y)
    ) / denominador

    b = media_y - m * media_x

    predicciones = [m * xi + b for xi in x]
    r2 = calcular_r2(y, predicciones)

    return {
        "modelo": "Lineal",
        "ecuacion": f"y = {m:.6f}x + {b:.6f}",
        "m": m,
        "b": b,
        "r2": r2,
        "predicciones": predicciones
    }


def ajuste_cuadratico(x, y):
    import numpy as np

    x, y = validar_dos_variables(x, y)

    if len(set(x)) < 3:
        raise ValueError(
            "El ajuste cuadrático necesita al menos tres valores X diferentes."
        )

    a, b, c = np.polyfit(x, y, 2)

    predicciones = [
        a * xi ** 2 + b * xi + c
        for xi in x
    ]

    return {
        "modelo": "Cuadrático",
        "ecuacion": f"y = {a:.6f}x² + {b:.6f}x + {c:.6f}",
        "a": float(a),
        "b": float(b),
        "c": float(c),
        "r2": calcular_r2(y, predicciones),
        "predicciones": predicciones
    }


def ajuste_exponencial(x, y):
    import numpy as np

    x, y = validar_dos_variables(x, y)

    if any(valor <= 0 for valor in y):
        raise ValueError(
            "El ajuste exponencial requiere que todos los valores Y sean positivos."
        )

    b, log_a = np.polyfit(x, np.log(y), 1)

    a = math.exp(float(log_a))

    predicciones = [
        a * math.exp(float(b) * xi)
        for xi in x
    ]

    return {
        "modelo": "Exponencial",
        "ecuacion": f"y = {a:.6f} · e^({b:.6f}x)",
        "a": a,
        "b": float(b),
        "r2": calcular_r2(y, predicciones),
        "predicciones": predicciones
    }


def predecir_valor(resultado, x):
    x = float(x)
    modelo = resultado["modelo"].lower()

    if modelo == "lineal":
        return resultado["m"] * x + resultado["b"]

    if modelo == "cuadrático":
        return (
            resultado["a"] * x ** 2
            + resultado["b"] * x
            + resultado["c"]
        )

    if modelo == "exponencial":
        return resultado["a"] * math.exp(resultado["b"] * x)

    raise ValueError("Modelo de predicción desconocido.")