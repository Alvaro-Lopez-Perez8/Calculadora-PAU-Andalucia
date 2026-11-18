# *************************************************************************************
# Copyright © 2027 Álvaro López Pérez
# Este archivo forma parte de "Calculadora PAU Andalucía 2027".

# “Calculadora PAU Andalucía (2027)” se distribuye bajo la Licencia de Uso,
# Distribución y Adaptación “ALOPPER BY-RC-SA-NAI v1.0” (texto completo en LICENSE.txt)
# Se permite el uso, copia, distribución gratuita y modificación bajo la misma
# licencia, con atribución obligatoria y enlace a la versión original gratuita.

# Versión original gratuita:
#   https://drive.google.com/drive/folders/1wqzLrA6vG_kt93CTAKJ6Gax0JJEQPa__
# Repositorio oficial:
#   https://github.com/Alvaro-Lopez-Perez8/Calculadora-PAU-Andalucia.git

# No se permite vender, sublicenciar, explotar comercialmente, poner detrás de pago
# ni usar este archivo, el programa o sus contenidos para entrenamiento, ajuste,
# evaluación o desarrollo de sistemas de inteligencia artificial sin autorización
# previa, expresa y por escrito del titular.
# *************************************************************************************

# -------------------------------------------------------------------------------------
# Función que divide a entre b y redondea el resultado al número de decimales deseado
# (el 5 sube). Trabaja solo con enteros, para evitar los errores de los decimales.
#
# Entradas: a (numerador), b (denominador), cifras (nº de decimales deseado)
# Salidas: a/b redondeado, como entero multiplicado por 10**cifras.
#          Ejemplo: Redondear(1, 8, 2) devuelve 13 (es decir, 0,13).
# PRE: a >= 0, b > 0, a y b enteros
# -------------------------------------------------------------------------------------
def Redondear(a, b, cifras):
    #Sumamos 0.5 y quitamos los decimales
    #El operador // es la división que descarta los decimales.
    return (2 * a * 10**cifras + b) // (2 * b)

# -------------------------------------------------------------------------------------
# Función que convierte un curso en una fracción (arriba, abajo) cuyo valor es la
# media de ese curso en milésimas. No divide: la división se aplaza al final para poder
# redondear una sola vez.
#
# Entradas: curso, que puede ser
#           - una media (número con hasta 2 decimales), o
#           - una lista de notas enteras de 0 a 10.
# Salidas: tupla (arriba, abajo) de enteros
# PRE: curso ya validado por validar_datos
# -------------------------------------------------------------------------------------
def FraccionCurso(curso):
    #Si es una lista
    if isinstance(curso, list):
        #Numerador: suma de notas en milésimas
        #Denominador: número de notas
        return (sum(curso) * 1000, len(curso))

    #Si ya es una media
    #Numerador: Media en milésimas.
    #Denominador: 1 (no hace falta dividir)
    #round() es necesario para evitar errores al multiplicar por 1000
    return (round(curso * 1000), 1)

# -------------------------------------------------------------------------------------
# Función que calcula la media de Bachillerato y la nota correspondiente.
#
# Entradas: lista en formato [curso] o [curso1, curso2], donde cada curso es una media
#           o una lista de notas (ver FraccionCurso).
# Salidas: media y nota de Bachillerato en milésimas
# PRE: lista ya validada: 1 o 2 elementos
# -------------------------------------------------------------------------------------
def CalcularBachillerato(notas):
    #Si solo se ha introducido la media de Bachillerato
    if len(notas) == 1:
        #Un solo valor: es directamente la media de Bachillerato.
        arriba, abajo = FraccionCurso(notas[0])

    #Si se ha introducido algo diferente a la media de Bachillerato
    else:
        a1, b1 = FraccionCurso(notas[0])
        a2, b2 = FraccionCurso(notas[1])
        #Media de dos fracciones:
        arriba = a1 * b2 + a2 * b1
        abajo = 2 * b1 * b2

    #Redondeamos la media a la centésima.
    media = Redondear(arriba, 10 * abajo, 0) * 10

    #Calcular la nota de Bachillerato es lo mismo que multiplicar por 0.6
    #(multiplicar por 6 y dividir por 10)
    nota = Redondear(media * 6, 10, 0)

    return media, nota

# -------------------------------------------------------------------------------------
# Función que calcula la media y la nota correspondientes a los exámenes obligatorios
# de la Fase de Acceso.
#
# Entradas: Diccionario con las notas de los exámenes.
# Salidas: Media y nota de los exámenes obligatorios en milésimas.
# PRE: Diccionario validado previamente.
# -------------------------------------------------------------------------------------
def CalcularFaseObligatoria(acceso):
    notas = []

    #Pasamos todas las notas a milésimas
    notas.append(round(acceso["Lengua"] * 1000))
    notas.append(round(acceso["HoF"] * 1000))
    notas.append(round(acceso["Idioma"] * 1000))
    notas.append(round(acceso["Troncal"][1] * 1000))

    #Calculamos la media
    media = Redondear(sum(notas), len(notas), 0)

    #Calculamos la nota proveniente de los exámenes, que es lo mismo que multiplicar
    #por 0.4 (multiplicar por 4 y dividir por 10)
    nota = Redondear(media * 4, 10, 0)

    return media, nota

# -------------------------------------------------------------------------------------
# Función que devuelve los avisos pertinentes sobre la Fase de Acceso.
#
# Entradas: Media de la Fase Obligatoria, nota de la Fase de Acceso, diccionario con
#           los mínimos necesarios de cada uno.
# Salidas: lista con los códigos de los avisos pertinentes.
# PRE: media, nota, y CONST_MIN vienen ya en milésimas.
# -------------------------------------------------------------------------------------
def AvisosFaseAcceso(media, nota, CONST_MIN):
    avisos = []

    if(media < CONST_MIN["ACCESO_MEDIA_BAJA"]):
        avisos.append(["ACCESO_MEDIA_BAJA", None])

    if(nota < CONST_MIN["ACCESO_NOTA_BAJA"]):
        avisos.append(["ACCESO_NOTA_BAJA", None])

    return avisos

# PRUEBAS
if __name__ == "__main__":
    pruebas = [
        ({"Lengua": 7.5, "HoF": 6.0, "Idioma": 8.0, "Troncal": ["a", 9.0]}, 3050, 7625),
        ({"Lengua": 7.51, "HoF": 6.0, "Idioma": 8.0, "Troncal": ["a", 9.0]}, 3051, 7628),
        ({"Lengua": 1.0, "HoF": 8.76, "Idioma": 9.65, "Troncal": ["a", 7.45]}, 2686, 6715),
        ({"Lengua": 10, "HoF": 10, "Idioma": 10, "Troncal": ["a", 10]}, 4000, 10000),
    ]
    for entrada, media_esperada, nota_esperada in pruebas:
        nota, media = CalcularFaseAcceso(entrada)
        print("M_OK " if (media == media_esperada) else "M_MAL", entrada, media, media_esperada)
        print("N_OK " if (nota == nota_esperada) else "N_MAL", entrada, nota, nota_esperada)

# -------------------------------------------------------------------------------------
# FUNCIONES ANTERIORES
# -------------------------------------------------------------------------------------
def obtener_nota_opcionales (Pond, T, nota_T, ao, notas_ao):
    #Calculamos la cantidad de nota a obtener de las asignaturas opcionales (max=4)
    #Buscamos las notas ya ponderadas
    notas_pond = []

    #Nota de la troncal ponderada (si está aprobada)
    if(nota_T >= 5):
        notas_pond.append((T, Pond[T]*nota_T))

    #Añadimos las notas de las opcionales
    for i in range(len(ao)):
        if notas_ao[i] >= 5:
            notas_pond.append((ao[i], round((Pond[ao[i]]*notas_ao[i]), 3)))

    #Ordenamos la lista de mayor a menor según el segundo elemento
    notas_pond.sort(key=lambda x:x[1], reverse=True)
    
    #Eliminamos todas las asignaturas que no ponderen
    notas_pond = [x for x in notas_pond if x[1] != 0] #Eliminamos las que no ponderen

    #Si Matemáticas II y Matemáticas Aplicadas ponderan 0.2, entonces eliminamos la que menos pondere
    mensaje_mates = ""
    mates_cursadas = [x for x in notas_pond if x[0] in ("Matemáticas II", "Matemáticas Aplicadas a las CCSS")]
    ponderan_doble = ((Pond["Matemáticas II"] == 0.2) and (Pond["Matemáticas Aplicadas a las CCSS"] == 0.2))
    
    if((len(mates_cursadas) == 2) and ponderan_doble):
        for asignatura in notas_pond:
            if((asignatura[0] == "Matemáticas II") or (asignatura[0] == "Matemáticas Aplicadas a las CCSS")):
                #Mensaje para mostrar al usuario
                mensaje_mates = "\n\n\t\t*AVISO. Al tener nota superior " + mates_cursadas[0][0] + ", para esta carrera no ponderará " + mates_cursadas[-1][0]

                #Eliminamos la que menos nota tiene
                notas_pond.remove(mates_cursadas[-1])
                break
    
    #Separamos los dos mayores (2 primeros elementos)
    top2 = notas_pond[:2]

    #Sumamos los segundos valores de los dos elementos
    nota_ao = round(sum([x[1] for x in top2]), 3)

    #Devolvemos la tupla, la lista y la suma
    return top2, nota_ao, notas_pond, mensaje_mates

def buscar_lugar(carrera, notas_corte, nota):
    #Creeamos una lista que será la salida
    lugares = []
    
    #Creamos un diccionario de lugares donde entra, otros donde entra justo, y otros donde no entra
    lugares_A = {}
    lugares_B = {}
    lugares_C = {}
    
    #Vamos de universidad en universidad
    for universidad in notas_corte[carrera].keys():
        #Vamos de facultad en facultad
        for facultad in notas_corte[carrera][universidad].keys():
            clave = (universidad, facultad)
            
            nota_c = float(notas_corte[carrera][universidad][facultad])
            
            if nota > nota_c:
                lugares_A[clave] = round((nota - nota_c), 3)
            elif nota == nota_c:
                lugares_B[clave] = 0
            else:
                lugares_C[clave] = round((nota_c - nota), 3)
    
    #Ordenamos de mayor a menor segun el margen (lugares_B es innecesario)
    lugares_A = dict(sorted(lugares_A.items(), key=lambda x: x[1], reverse=False))
    lugares_C = dict(sorted(lugares_C.items(), key=lambda x: x[1], reverse=False))

    #Guardamos todo en lugares
    lugares.append(lugares_A)
    lugares.append(lugares_B)
    lugares.append(lugares_C)
    
    #Devolvemos lugares
    return lugares