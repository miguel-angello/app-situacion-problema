# logica.py: los cálculos y los textos de tu app.
# La app muestra lo que guardes en las variables de este archivo.
# No necesitas cambiar app.py.
# Solo ciclos, condicionales, listas y funciones.

from datos import cargar


# ==============================================================
# TU BASE DE DATOS
# ==============================================================

ARCHIVO = "visitas_tienda_en_linea.csv"

filas = cargar(ARCHIVO)


# ==============================================================
# TU APP
# ==============================================================

nombre_app = "Visitas a la Google Store online"
descripcion_app = "Qué productos conviene destacar para mejorar las ventas"

persona = "Samuel"
quien_es = "Encargado de la oficina de diseño de Google Store en línea"
decision = "Determinar como organizar la navegación y que productos mostrar destacados en la página principal."


# ==============================================================
# FUNCIONES QUE USAN LAS TRES PREGUNTAS
# ==============================================================

# Regresa True si el valor de una columna dice que sí.
def es_si(valor):
    if valor == "Sí" or valor == "Si" or valor == True:
        return True
    return False


# Regresa la lista de categorías, sin repetir.
# No se cuentan "No vio productos" ni "No especificado", porque no son categorías.
def lista_de_categorias(filas):
    categorias = []
    for fila in filas:
        categoria = fila["categoria_mas_vista"]
        if categoria != "No vio productos" and categoria != "No especificado":
            if categoria not in categorias:
                categorias.append(categoria)
    return categorias


# Regresa solo las visitas en las que la categoría más vista fue la que se pide.
def visitas_de_categoria(filas, categoria):
    visitas = []
    for fila in filas:
        if fila["categoria_mas_vista"] == categoria:
            visitas.append(fila)
    return visitas


# Cuenta cuántas visitas tienen "Sí" en una columna.
def contar_si(visitas, columna):
    total = 0
    for fila in visitas:
        if es_si(fila[columna]):
            total = total + 1
    return total


# Calcula el promedio de una columna numérica.
def promedio(visitas, columna):
    if len(visitas) == 0:
        return 0
    suma = 0
    for fila in visitas:
        suma = suma + float(fila[columna])
    return suma / len(visitas)


# Ordena dos listas (nombres y valores) de mayor a menor según los valores.
# Usa el método de selección: busca el mayor, lo pasa a la lista nueva y repite.
def ordenar_de_mayor_a_menor(nombres, valores):
    nombres_pendientes = []
    valores_pendientes = []
    for i in range(len(nombres)):
        nombres_pendientes.append(nombres[i])
        valores_pendientes.append(valores[i])

    nombres_ordenados = []
    valores_ordenados = []
    while len(valores_pendientes) > 0:
        posicion_mayor = 0
        for i in range(len(valores_pendientes)):
            if valores_pendientes[i] > valores_pendientes[posicion_mayor]:
                posicion_mayor = i
        nombres_ordenados.append(nombres_pendientes.pop(posicion_mayor))
        valores_ordenados.append(valores_pendientes.pop(posicion_mayor))
    return nombres_ordenados, valores_ordenados


categorias = lista_de_categorias(filas)


# Para calcular porcentajes confiables, una categoría necesita suficientes visitas.
# Por ejemplo, con solo 2 visitas, 1 compra daría una conversión del 50 %.
MINIMO_VISITAS = 30

def categorias_con_suficientes_visitas():
    resultado = []
    for categoria in categorias:
        if len(visitas_de_categoria(filas, categoria)) >= MINIMO_VISITAS:
            resultado.append(categoria)
    return resultado

categorias_confiables = categorias_con_suficientes_visitas()


# ==============================================================
# PREGUNTA 1
# ==============================================================

pregunta_1 = "¿Qué categorías tienen la mejor tasa de conversión?"

# ---------- Funciones auxiliares ----------

# Tasa de conversión: (visitas con compra ÷ total de visitas) × 100
def tasa_de_conversion(visitas):
    if len(visitas) == 0:
        return 0
    compras = contar_si(visitas, "compro")
    return compras / len(visitas) * 100


# Promedio de monto_usd, pero solo de las visitas que sí compraron.
# Algunas compras no tienen monto registrado (celda vacía); esas se saltan.
def monto_promedio_de_compra(visitas):
    suma = 0
    compras = 0
    for fila in visitas:
        if es_si(fila["compro"]) and fila["monto_usd"] != "" and fila["monto_usd"] != None:
            suma = suma + float(fila["monto_usd"])
            compras = compras + 1
    if compras == 0:
        return 0
    return suma / compras


# Regresa las categorías y sus tasas, ordenadas de mayor a menor tasa.
def categorias_por_conversion():
    tasas = []
    for categoria in categorias_confiables:
        visitas = visitas_de_categoria(filas, categoria)
        tasas.append(tasa_de_conversion(visitas))
    return ordenar_de_mayor_a_menor(categorias_confiables, tasas)


# ---------- Respuesta ----------
def calcular_detalle_1():
    nombres, tasas = categorias_por_conversion()

    texto = "Las categorías con mejor tasa de conversión son "
    for i in range(3):
        visitas = visitas_de_categoria(filas, nombres[i])
        monto = monto_promedio_de_compra(visitas)
        texto = texto + nombres[i] + " (" + str(round(tasas[i], 1)) + " % de "
        texto = texto + str(len(visitas)) + " visitas, compra promedio de $" + str(round(monto, 2)) + " USD)"
        if i == 0:
            texto = texto + ", "
        elif i == 1:
            texto = texto + " y "
    texto = texto + ". Son las candidatas a destacar en la página principal."
    ultima = len(nombres) - 1
    texto = texto + " La de menor conversión es " + nombres[ultima] + " (" + str(round(tasas[ultima], 1)) + " %)."
    return texto

detalle_1 = calcular_detalle_1()

# Respuesta corta: la app la muestra en letra grande.
def calcular_respuesta_1():
    nombres, tasas = categorias_por_conversion()
    return nombres[0] + " (" + str(round(tasas[0], 1)) + " %)"

respuesta_1 = calcular_respuesta_1()

# ---------- Gráfica ----------
titulo_grafica_1 = "Tasa de conversión por categoría (%)"

opciones_grafica_1, tasas_ordenadas_1 = categorias_por_conversion()

def calcular_valores_grafica_1(opciones):
    valores = []
    for opcion in opciones:
        visitas = visitas_de_categoria(filas, opcion)
        valor = round(tasa_de_conversion(visitas), 1)
        valores.append(valor)
    return valores

valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)

# ---------- Cómo se calculó ----------
pasos_1 = [
    "Se leyeron todas las visitas y se hizo la lista de categorías, sin contar 'No vio productos' ni 'No especificado'.",
    "Para cada categoría se separaron las visitas en las que fue la categoría más vista.",
    "Se contó el total de visitas de cada categoría y cuántas tienen compro = Sí.",
    "Se dejaron fuera las categorías con menos de 30 visitas, porque con tan pocos datos el porcentaje no es confiable.",
    "Se calculó la tasa de conversión: (visitas con compra ÷ total de visitas) × 100.",
    "Se calculó el monto promedio de compra con monto_usd, solo en las visitas que compraron y que tienen el monto registrado.",
    "Se ordenaron las categorías de mayor a menor tasa de conversión.",
]
pasos_1.append("Resultado: " + detalle_1)


# ==============================================================
# PREGUNTA 2
# ==============================================================

pregunta_2 = "¿Qué categorías visitan más los usuarios y cuáles no?"

# ---------- Funciones auxiliares ----------

# Total de visitas que tienen alguna categoría (para sacar porcentajes).
def total_visitas_con_categoria():
    total = 0
    for categoria in categorias:
        total = total + len(visitas_de_categoria(filas, categoria))
    return total


# Regresa las categorías y su número de visitas, ordenadas de mayor a menor.
def categorias_por_visitas():
    conteos = []
    for categoria in categorias:
        conteos.append(len(visitas_de_categoria(filas, categoria)))
    return ordenar_de_mayor_a_menor(categorias, conteos)


# Texto con los datos de una categoría: visitas, porcentaje y promedios.
def describir_categoria(categoria, total):
    visitas = visitas_de_categoria(filas, categoria)
    porcentaje = len(visitas) / total * 100
    productos = promedio(visitas, "productos_vistos")
    segundos = promedio(visitas, "segundos_activo")
    texto = categoria + " (" + str(len(visitas)) + " visitas, " + str(round(porcentaje, 1)) + " %, "
    texto = texto + str(round(productos, 1)) + " productos vistos y " + str(round(segundos)) + " s activos en promedio)"
    return texto


# ---------- Respuesta ----------
def calcular_detalle_2():
    nombres, conteos = categorias_por_visitas()
    total = total_visitas_con_categoria()

    texto = "Las categorías más visitadas son "
    for i in range(3):
        texto = texto + describir_categoria(nombres[i], total)
        if i == 0:
            texto = texto + ", "
        elif i == 1:
            texto = texto + " y "

    texto = texto + ". Las menos visitadas son "
    ultima = len(nombres) - 1
    for i in range(ultima - 2, ultima + 1):
        texto = texto + describir_categoria(nombres[i], total)
        if i == ultima - 2:
            texto = texto + ", "
        elif i == ultima - 1:
            texto = texto + " y "
    texto = texto + ". Los porcentajes son respecto a las " + str(total) + " visitas en las que se vio alguna categoría."
    return texto

detalle_2 = calcular_detalle_2()

# Respuesta corta: la app la muestra en letra grande.
def calcular_respuesta_2():
    nombres, conteos = categorias_por_visitas()
    ultima = len(nombres) - 1
    return "Más: " + nombres[0] + ". Menos: " + nombres[ultima]

respuesta_2 = calcular_respuesta_2()

# ---------- Gráfica ----------
titulo_grafica_2 = "Número de visitas por categoría"

opciones_grafica_2, conteos_ordenados_2 = categorias_por_visitas()

def calcular_valores_grafica_2(opciones):
    valores = []
    for opcion in opciones:
        valor = len(visitas_de_categoria(filas, opcion))
        valores.append(valor)
    return valores

valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)

# ---------- Cómo se calculó ----------
pasos_2 = [
    "Se agruparon las visitas por categoria_mas_vista, sin contar 'No vio productos' ni 'No especificado'.",
    "Se contó en cuántas visitas fue la categoría más vista.",
    "Se calculó el porcentaje de cada categoría respecto al total de visitas con categoría.",
    "Se calculó el promedio de productos_vistos y de segundos_activo de cada categoría.",
    "Se ordenaron las categorías de mayor a menor número de visitas y se separaron las tres más visitadas y las tres menos visitadas.",
]
pasos_2.append("Resultado: " + detalle_2)


# ==============================================================
# PREGUNTA 3
# ==============================================================

pregunta_3 = "¿En qué categorías abandonan más los usuarios sin comprar, y en qué paso lo hacen?"

# ---------- Funciones auxiliares ----------

# Tasa de abandono: (visitas sin compra ÷ total de visitas) × 100
def tasa_de_abandono(visitas):
    if len(visitas) == 0:
        return 0
    sin_compra = len(visitas) - contar_si(visitas, "compro")
    return sin_compra / len(visitas) * 100


# Cuenta cuántas visitas sin compra se quedaron en cada paso del embudo.
# Regresa una lista de 3 números:
#   [vieron pero no agregaron al carrito,
#    agregaron al carrito pero no iniciaron el pago,
#    iniciaron el pago pero no compraron]
def abandonos_por_paso(visitas):
    no_agregaron = 0
    no_iniciaron_pago = 0
    no_compraron = 0
    for fila in visitas:
        if not es_si(fila["compro"]):
            if es_si(fila["inicio_pago"]):
                no_compraron = no_compraron + 1
            elif es_si(fila["agrego_al_carrito"]):
                no_iniciaron_pago = no_iniciaron_pago + 1
            else:
                no_agregaron = no_agregaron + 1
    return [no_agregaron, no_iniciaron_pago, no_compraron]


nombres_de_pasos = [
    "vieron productos pero no agregaron al carrito",
    "agregaron al carrito pero no iniciaron el pago",
    "iniciaron el pago pero no compraron",
]


# Regresa el nombre del paso donde se pierden más usuarios.
def paso_con_mas_abandono(visitas):
    pasos = abandonos_por_paso(visitas)
    posicion_mayor = 0
    for i in range(len(pasos)):
        if pasos[i] > pasos[posicion_mayor]:
            posicion_mayor = i
    return nombres_de_pasos[posicion_mayor]


# Regresa las categorías y sus tasas de abandono, de mayor a menor.
def categorias_por_abandono():
    tasas = []
    for categoria in categorias_confiables:
        visitas = visitas_de_categoria(filas, categoria)
        tasas.append(tasa_de_abandono(visitas))
    return ordenar_de_mayor_a_menor(categorias_confiables, tasas)


# ---------- Respuesta ----------
def calcular_detalle_3():
    nombres, tasas = categorias_por_abandono()

    texto = "Las categorías con más abandono son "
    for i in range(3):
        texto = texto + nombres[i] + " (" + str(round(tasas[i], 1)) + " %)"
        if i == 0:
            texto = texto + ", "
        elif i == 1:
            texto = texto + " y "
    texto = texto + ". "

    # Revisar en qué paso se pierde más gente en todas las categorías
    paso_general = paso_con_mas_abandono(visitas_de_categoria(filas, nombres[0]))
    todas_iguales = True
    for categoria in categorias_confiables:
        if paso_con_mas_abandono(visitas_de_categoria(filas, categoria)) != paso_general:
            todas_iguales = False

    if todas_iguales:
        texto = texto + "En todas las categorías, la mayoría de los usuarios que no compran " + paso_general + "."
    else:
        texto = texto + "En " + nombres[0] + ", la mayoría de los usuarios que no compran " + paso_general + "."

    # Detalle por paso de la categoría con más abandono
    pasos = abandonos_por_paso(visitas_de_categoria(filas, nombres[0]))
    texto = texto + " En " + nombres[0] + ": " + str(pasos[0]) + " visitas " + nombres_de_pasos[0] + ", "
    texto = texto + str(pasos[1]) + " " + nombres_de_pasos[1] + " y " + str(pasos[2]) + " " + nombres_de_pasos[2] + "."
    return texto

detalle_3 = calcular_detalle_3()

# Respuesta corta: la app la muestra en letra grande.
def calcular_respuesta_3():
    nombres, tasas = categorias_por_abandono()
    pasos_cortos = ["antes del carrito", "en el carrito", "en el pago"]
    paso = paso_con_mas_abandono(visitas_de_categoria(filas, nombres[0]))
    for i in range(len(nombres_de_pasos)):
        if nombres_de_pasos[i] == paso:
            paso_corto = pasos_cortos[i]
    return nombres[0] + " (" + str(round(tasas[0], 1)) + " %), " + paso_corto

respuesta_3 = calcular_respuesta_3()

# ---------- Gráfica ----------
titulo_grafica_3 = "Tasa de abandono sin compra por categoría (%)"

opciones_grafica_3, tasas_ordenadas_3 = categorias_por_abandono()

def calcular_valores_grafica_3(opciones):
    valores = []
    for opcion in opciones:
        visitas = visitas_de_categoria(filas, opcion)
        valor = round(tasa_de_abandono(visitas), 1)
        valores.append(valor)
    return valores

valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)

# ---------- Cómo se calculó ----------
pasos_3 = [
    "Se agruparon las visitas por categoria_mas_vista, sin contar 'No vio productos' ni 'No especificado'.",
    "Para cada categoría se contaron las visitas totales y las visitas que compraron.",
    "Se dejaron fuera las categorías con menos de 30 visitas, porque con tan pocos datos el porcentaje no es confiable.",
    "Se calculó la tasa de abandono: (visitas sin compra ÷ total de visitas) × 100.",
    "Cada visita sin compra se clasificó en el paso donde se detuvo: no agregó al carrito, agregó pero no inició el pago, o inició el pago pero no compró.",
    "Se identificó el paso con más abandonos en cada categoría.",
    "Se ordenaron las categorías de mayor a menor tasa de abandono.",
]
pasos_3.append("Resultado: " + detalle_3)
