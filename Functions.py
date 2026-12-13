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
# Función que comprueba que un número tiene como máximo el número de decimales deseado.
#
# Entradas: número real, dec_deseados
# Salidas: decimales_ok
# PRE: dec_deseados = 0, 2 o 3
# -------------------------------------------------------------------------------------
def CompruebaDecimales (num_original, dec_deseados):
    potencia = pow(10, dec_deseados)

    #Pasamos el número a entero
    num = round(num_original * potencia)

    #Comprobamos si el número original es el mismo que al dividir
    decimales_ok = (num_original == (num / potencia))

    return decimales_ok

# -------------------------------------------------------------------------------------
# Función que comprueba que una nota tiene el formato adecuado. Comunica algún error
# a través de variables booleanas.
#
# Entradas: nota, dec_deseados
# Salidas: decimales_mal, nota_out_of_range
# -------------------------------------------------------------------------------------
def CompruebaNota (nota, decimales):
    #Comprobamos el número de decimales
    decimales_mal = not CompruebaDecimales(nota, decimales)

    nota_out_of_range = False

    if not decimales_mal:
        #Debe estar entre 0 y 10
        nota_out_of_range = ((nota < 0) or (nota > 10))

    return decimales_mal, nota_out_of_range

# -------------------------------------------------------------------------------------
# Función que comprueba que una asignatura tiene el formato adecuado. Devuelve una
# lista con los errores.
#
# Entradas: asignatura (par [asig, nota]), num_asignatura, DIC_CONST
# Salidas: lista de errores
# -------------------------------------------------------------------------------------
def CompruebaAsignatura (asignatura, num_asignatura, DIC_CONST):
    errores = []

    #La asignatura no puede estar vacía
    if(asignatura[0] is None):
        errores.append(["FALTA_ASIGNATURA", num_asignatura])
    
    #Comprobamos la nota
    if(asignatura[1] is None):
        errores.append(["FALTA_NOTA", num_asignatura])

    else:
        decimales_mal, nota_out_of_range = CompruebaNota(asignatura[1],
                                                         DIC_CONST["MAX_DEC"])
        
        if(decimales_mal):
            errores.append(["NOTA_INVALID_FORMAT", num_asignatura])
        elif(nota_out_of_range):
            errores.append(["NOTA_OUT_OF_RANGE", num_asignatura])

    return errores

# -------------------------------------------------------------------------------------
# Función que comprueba que todos los datos de Bachillerato tengan el formato correcto
# para realizar los cálculos, y devuelve errores si se detecta alguno.
#
# Entradas: notas_bach, DIC_CONST
# Salidas: lista de errores
# -------------------------------------------------------------------------------------
def ValidarBachillerato (notas_bach, DIC_CONST):
    errores = []
    longitud = len(notas_bach)

    #Si la longitud es 1
    if(longitud == 1):
        #Debe ser una nota (la media de Bachillerato)
        if(isinstance(notas_bach[0], list)):
            errores.append(["BACH_INVALID_FORMAT", None])

        #No puede estar vacía
        elif(notas_bach[0] is None):
            errores.append(["BACH_FALTA_NOTA", [-1, -1]])

        else:
            decimales_mal, nota_out_of_range = CompruebaNota(notas_bach[0],
                                                             DIC_CONST["MAX_DEC_BACH"])

            if(decimales_mal):
                errores.append(["BACH_NOTA_INVALID_FORMAT", [-1, -1]])
            elif(nota_out_of_range):
                errores.append(["BACH_NOTA_OUT_OF_RANGE", [-1, -1]])

    #Si la longitud es 2
    elif(longitud == 2):
        #Recorremos la lista
        for i in range(longitud):
            #Si es una lista (notas de un curso)
            if(isinstance(notas_bach[i], list)):
                longitud_curso = len(notas_bach[i])

                #Debe tener 8 o 9 elementos
                if((longitud_curso == 8) or (longitud_curso == 9)):
                    #Recorremos todas las notas y nos aseguramos que sean correctas
                    for j in range(longitud_curso):
                        #No puede estar vacía
                        if(notas_bach[i][j] is None):
                            errores.append(["BACH_FALTA_NOTA", [i, j]])

                        else:
                            decimales_mal, nota_out_of_range = CompruebaNota(
                                                            notas_bach[i][j], 0)
                            
                            if(decimales_mal):
                                errores.append(["BACH_NOTA_INVALID_FORMAT", [i, j]])
                            elif(nota_out_of_range):
                                errores.append(["BACH_NOTA_OUT_OF_RANGE", [i, j]])
                else:
                    errores.append(["BACH_CURSO_INVALID_NUM", i])

            #Si es una nota (media de un curso)
            #No puede estar vacía
            elif(notas_bach[i] is None):
                errores.append(["BACH_FALTA_NOTA", [i, -1]])

            else:
                decimales_mal, nota_out_of_range = CompruebaNota(notas_bach[i],
                                                        DIC_CONST["MAX_DEC_BACH"])
                
                if(decimales_mal):
                    errores.append(["BACH_NOTA_INVALID_FORMAT", [i, -1]])
                elif(nota_out_of_range):
                    errores.append(["BACH_NOTA_OUT_OF_RANGE", [i, -1]])
    
    else:
        errores.append(["BACH_INVALID_NUM", None])

    return errores

# -------------------------------------------------------------------------------------
# Función que comprueba que todos los datos de la Fase de Acceso tengan el formato
# correcto para realizar los cálculos, y devuelve errores si se detecta alguno.
#
# Entradas: acceso, DIC_CONST
# Salidas: lista de errores
# -------------------------------------------------------------------------------------
def ValidarFaseAcceso (acceso, DIC_CONST):
    errores = []

    #Comprobamos Lengua
    errores.extend(CompruebaAsignatura(["Lengua Castellana y Literatura",
                                        acceso["Lengua"]], 0, DIC_CONST))

    #Comprobamos HoF
    errores.extend(CompruebaAsignatura(acceso["HoF"], 1, DIC_CONST))

    #Comprobamos el Idioma
    errores.extend(CompruebaAsignatura(acceso["Idioma"], 2, DIC_CONST))

    #Comprobamos la troncal
    errores.extend(CompruebaAsignatura(acceso["Troncal"], 3, DIC_CONST))
    
    return errores

# -------------------------------------------------------------------------------------
# Función que comprueba que todos los datos de la Fase de Admisión tengan el formato
# correcto para realizar los cálculos, y devuelve errores si se detecta alguno.
#
# Entradas: acceso, admisión, DIC_CONST
# Salidas: lista de errores
# -------------------------------------------------------------------------------------
def ValidarFaseAdmision (acceso, admision, DIC_CONST):
    errores = []
    asig_previas = []
    longitud = len(admision)

    #Comprobamos que el número de asignaturas es correcto
    if(longitud > DIC_CONST["MAX_NUM_ASIG"]):
        errores.append(["ADMISION_DEMASIADAS", None])

    else:
        if(longitud == DIC_CONST["MAX_NUM_ASIG"]):
            #Comprobamos que si alcanzamos el número máximo, hay SLE
            pos = 0
            hay_sle = False
            while((not hay_sle) and (pos < longitud)):
                if(admision[pos][0] == "Segunda Lengua Extranjera"):
                    hay_sle = True
                pos += 1

            if(not hay_sle):
                errores.append(["ADMISION_NO_SLE", None])

        #Comprobamos que no hay asignaturas repetidas
        #No puede coincidir con Historia/Filosofía en la Fase de Acceso
        asig_previas.append(acceso["HoF"][0])

        #No puede coincidir con la Troncal en al Fase de Acceso
        asig_previas.append(acceso["Troncal"][0])

        #Vamos de asignatura en asignatura
        for i in range(longitud):
            asignatura, nota = admision[i]

            #Comprobamos que la asignatura no esté ya repetida
            if(asignatura in asig_previas):
                errores.append(["ASIGNATURA_REPETIDA", asignatura])

            else:
                asig_previas.append(asignatura)
                
                #Si la asignatura es SLE, comprobamos que no tiene el mismo idioma
                #que la original
                if(asignatura == "Segunda Lengua Extranjera"):
                    if((acceso["Idioma"][0] is not None)
                      and (nota[0] == acceso["Idioma"][0])):
                        errores.append(["SLE_IDIOMA_REPETIDO", None])

                    errores.extend(CompruebaAsignatura(nota, i+4, DIC_CONST))
                
                #Si la asignatura no es SLE
                else:
                    errores.extend(CompruebaAsignatura(admision[i], i+4, DIC_CONST))

    return errores

# -------------------------------------------------------------------------------------
# Función que comprueba que todos los datos tengan el formato correcto para realizar
# los cálculos, y devuelve errores si se detecta alguno.
#
# Entradas: notas_bach, acceso, admision, DIC_CONST
# Salidas: lista de errores
# -------------------------------------------------------------------------------------
def ValidarDatos (notas_bach, acceso, admision, DIC_CONST):
    errores = []

    #Comprobamos las notas de bachillerato
    errores.extend(ValidarBachillerato(notas_bach, DIC_CONST))

    #Comprobamos la Fase de Acceso
    errores.extend(ValidarFaseAcceso(acceso, DIC_CONST))

    #Comprobamos la Fase de Admisión
    errores.extend(ValidarFaseAdmision(acceso, admision, DIC_CONST))

    return errores

# -------------------------------------------------------------------------------------
# Función que divide a entre b y redondea el resultado al número de decimales deseado
# (el 5 sube). Trabaja solo con enteros, para evitar los errores de los decimales.
#
# Entradas: a (numerador), b (denominador), cifras (nº de decimales deseado)
# Salidas: a/b redondeado, como entero multiplicado por 10**cifras.
#          Ejemplo: Redondear(1, 8, 2) devuelve 13 (es decir, 0,13).
# PRE: a >= 0, b > 0, a y b enteros
# -------------------------------------------------------------------------------------
def Redondear (a, b, cifras):
    #Sumamos 0.5 y quitamos los decimales
    #El operador // es la división que descarta los decimales.
    return (2 * a * 10**cifras + b) // (2 * b)

# -------------------------------------------------------------------------------------
# Función que convierte un curso en una fracción (arriba, abajo) cuyo valor es la
# media de ese curso en milésimas. No divide: la división se aplaza al final para poder
# redondear una sola vez.
#
# Entradas: curso, que puede ser:
#           - una media (número con hasta 2 decimales)
#           - una lista de notas enteras de 0 a 10
# Salidas: tupla (arriba, abajo) de enteros
# PRE: curso ya validado por ValidarDatos
# -------------------------------------------------------------------------------------
def FraccionCurso (curso):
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
#           o una lista de notas (ver FraccionCurso)
# Salidas: media y nota de Bachillerato en milésimas
# PRE: ValidarBachillerato()
# -------------------------------------------------------------------------------------
def CalcularBachillerato (notas):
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
# Entradas: Diccionario con las notas de los exámenes
# Salidas: Media y nota de los exámenes obligatorios en milésimas
# PRE: ValidarFaseAcceso()
# -------------------------------------------------------------------------------------
def CalcularFaseObligatoria (acceso):
    notas = []

    #Pasamos todas las notas a milésimas
    notas.append(round(acceso["Lengua"] * 1000))
    notas.append(round(acceso["HoF"][1] * 1000))
    notas.append(round(acceso["Idioma"][1] * 1000))
    notas.append(round(acceso["Troncal"][1] * 1000))

    #Calculamos la media
    media = Redondear(sum(notas), len(notas), 0)

    #Calculamos la nota proveniente de los exámenes, que es lo mismo que multiplicar
    #por 0.4 (multiplicar por 4 y dividir por 10)
    nota = Redondear(media * 4, 10, 0)

    return media, nota

# -------------------------------------------------------------------------------------
# Función que incluye el aviso pertinente sobre la Fase de Acceso.
# El aviso se añade modificando el diccionario de avisos original.
#
# Entradas: Media de la Fase Obligatoria, nota de la Fase de Acceso, DIC_CONST, avisos
# PRE: media, nota, y los mínimos de DIC_CONST están en milésimas
# -------------------------------------------------------------------------------------
def AvisosFaseAcceso (media, nota, DIC_CONST, avisos):

    if(media < DIC_CONST["MEDIA_ACCESO"]):
        avisos["FASE_ACCESO"] = "ACCESO_MEDIA_BAJA"

    elif(nota < DIC_CONST["NOTA_ACCESO"]):
        avisos["FASE_ACCESO"] = "ACCESO_NOTA_BAJA"

# -------------------------------------------------------------------------------------
# Función que formatea las notas de la troncal y los exámenes de la Fase de Acceso para
# poder ser utilizadas posteriormente.
# Cambia las notas a milésimas, determina qué asignaturas cuentan y cuáles no, y
# devuelve los avisos en caso necesario.
# Aviso si se cursa adicionalmente historia o filosofía, aviso si una asignatura no
# cuenta. Los avisos se modifican en el diccionario original.
#
# Entradas: diccionario acceso, lista admisión, DIC_CONST, avisos
# Salidas: lista de pares [asignatura, nota en milésimas]
# PRE: los mínimos de DIC_CONST están en milésimas
# -------------------------------------------------------------------------------------
def ObtenerOpcionales (acceso, admision, DIC_CONST, avisos):
    opcionales = []

    #Obtenemos la nota de la troncal y vemos si cuenta
    nota_troncal = round(acceso["Troncal"][1] * 1000)

    if(nota_troncal >= DIC_CONST["NOTA_OPCIONAL"]):
        opcionales.append([acceso["Troncal"][0], nota_troncal])
    else:
        avisos["FASE_ADMISION"].append(["TRONCAL_SUSPENSA", None])

    #Recorremos las asignaturas de la Fase de Admisión y añadimos las que cuenten
    for i in range(len(admision)):
        asignatura, nota = admision[i]

        #Si la asignatura es historia o filosofía, no cuentan y mostramos aviso
        if((asignatura == "Historia de España") or
           (asignatura == "Historia de la Filosofía")):
            avisos["FASE_ADMISION"].append(["HOF_IGNORADA", i+4])

        #Si la asignatura es otra, contará si supera el mínimo
        else:
            #Si la asignatura es SLE, es un caso especial:
            if(asignatura == "Segunda Lengua Extranjera"):
                nota_opcional = round(nota[1] * 1000)
            else:
                nota_opcional = round(nota * 1000)

            if(nota_opcional >= DIC_CONST["NOTA_OPCIONAL"]):
                opcionales.append([asignatura, nota_opcional])
            else:
                avisos["FASE_ADMISION"].append(["OPCIONAL_SUSPENSA", i+4])

    #Devolvemos las asignaturas que cuentan
    return opcionales

# -------------------------------------------------------------------------------------
# Función que calcula la nota obtenida de las asignaturas opcionales según las
# ponderaciones de dichas asignaturas en el grado.
#
# Entradas: lista opcionales (pares [asignatura, nota]), diccionario con las
#           ponderaciones del grado
# Salidas: lista de pares [asignatura, nota ponderada], solo para aquellas
#          asignaturas que ponderen distinto de 0
# PRE: ObtenerOpcionales(), POND tiene las ponderaciones en décimas, POND no incluye
#      las asignaturas con ponderación 0
# -------------------------------------------------------------------------------------
def ObtenerPonderaciones (opcionales, POND):
    opcionales_pond = []

    #Recorremos todas las asignaturas opcionales
    for asignatura, nota in opcionales:
        #Si la ponderación de la asignatura es distinta de 0 (está en el diccionario)
        if(asignatura in POND):
            opcionales_pond.append([asignatura,
                                    Redondear((nota * POND[asignatura]), 10, 0)])

    #Devolvemos las asignaturas con las ponderaciones ya aplicadas
    return opcionales_pond

# -------------------------------------------------------------------------------------
# Función que aplica la norma que dice que, siempre que ambas matemáticas ponderen 0.2
# para la misma carrera, solo contará la que resulte más favorable, y la otra no
# podrá contar en absoluto.
# Si las dos matemáticas cuentan igual, entonces se eligirá por defecto conservar
# la que antes aparezca.
# Esta norma solo se aplica para cursos de entrada 2027/28 o superior (cuando el año
# de las notas de corte sea 2026 o superior).
# El aviso se incluye modificando el diccionario original.
#
# Entradas: lista opcionales (pares [asignatura, nota]), grado, diccionario con las
#           ponderaciones del grado, avisos
# Salidas: lista de pares [asignatura, nota ponderada] (habiendo eliminado una de las
#          matemáticas si es necesario)
# PRE: ObtenerPonderaciones(), POND tiene las ponderaciones en décimas
# -------------------------------------------------------------------------------------
def ComprobarMatematicas (opcionales_pond, grado, POND, avisos):
    opcionales_pond_revisadas = opcionales_pond.copy()

    #Comprobamos si se han cursado ambas matemáticas
    mates_cursadas = [x for x in opcionales_pond if x[0] in ("Matemáticas II",
                     "Matemáticas Aplicadas a las CCSS II")]

    if(len(mates_cursadas) == 2):
        #Comprobamos si ambas matemáticas ponderan 0.2
        mates_ponderan = 0

        if("Matemáticas II" in POND):
            if(POND["Matemáticas II"] == 2):
                mates_ponderan += 1

        if("Matemáticas Aplicadas a las CCSS II" in POND):
            if(POND["Matemáticas Aplicadas a las CCSS II"] == 2):
                mates_ponderan += 1

        if(mates_ponderan == 2):
            #Reordenamos las mates de mayor a menor nota
            mates_cursadas.sort(key=lambda x:x[1], reverse=True)

            #Eliminamos la que resulte menos favorable (la que menos puntos otorgue)
            opcionales_pond_revisadas.remove(mates_cursadas[-1])

            #Añadimos el aviso
            if(mates_cursadas[-1][0] == "Matemáticas II"):
                avisos[grado] = "MATES_II_NOPOND"
            else:
                avisos[grado] = "MATES_CS_NOPOND"

    return opcionales_pond_revisadas

# -------------------------------------------------------------------------------------
# Función que escoge y devuelve las dos asignaturas que más ponderan para un grado.
#
# Entradas: lista opcionales (pares [asignatura, nota]), DIC_CONST
# Salidas: lista de pares [asignatura, nota ponderada] (máximo 2 elementos, ordenados
#          de mayor a menor)
# PRE: ObtenerPonderaciones(), ComprobarMatematicas()
# -------------------------------------------------------------------------------------
def ObtenerTop (opcionales_pond, DIC_CONST):
    top2 = opcionales_pond.copy()

    #Reordenamos las asignaturas de mayor a menor nota aportada
    top2.sort(key=lambda x:x[1], reverse=True)

    #Nos quedamos con el número máximo
    return top2[:DIC_CONST["MAX_OPCIONALES"]]

# -------------------------------------------------------------------------------------
# Función que calcula la nota final para un grado.
#
# Entradas: nota de la Fase de Acceso, lista top2 de las opcionales
# Salidas: nota final del grado en milésimas
# PRE: ObtenerTop()
# -------------------------------------------------------------------------------------
def CalcularNotaGrado (nota_fase_acceso, top2):
    nota = nota_fase_acceso

    for _, nota_opc in top2:
        nota += nota_opc

    return nota

# -------------------------------------------------------------------------------------
# Función que compara la nota del grado con las distintas notas de corte y calcula el
# margen (positivo si entra, negativo si no).
#
# Entradas: nota del grado, lista con las notas de corte (formato ["universidad",
#           [["facultad", corte], ...]], ...])
# Salidas: lista reemplazando las notas de corte con el margen (formato
#          [["universidad", [["facultad", margen], ...]], ...])
# PRE: CalcularNotaGrado()
# -------------------------------------------------------------------------------------
def CompararNotasCorte (nota, NOTAS_CORTE):
    #Hacemos una copia de la lista
    notas_comparadas = []

    #Recorremos las universidades
    for i in range(len(NOTAS_CORTE)):
        universidad, lugares = NOTAS_CORTE[i]
        notas_comparadas.append([universidad, []])

        #Recorremos las facultades
        for j in range(len(lugares)):
            facultad, nota_c = lugares[j]

            notas_comparadas[i][1].append([facultad, nota - nota_c])

    return notas_comparadas

# -------------------------------------------------------------------------------------
# Función principal que calcula las notas y los grados en los que se entra.
#
# Entradas: notas_bach, acceso, admision, PONDERACIONES, NOTAS_CORTE, DIC_CONST
# Salidas: notas, grados, avisos
# PRE: ValidarDatos(), PONDERACIONES y NOTAS_CORTE deben tener los mismos grados
# -------------------------------------------------------------------------------------
def Calcular (notas_bach, acceso, admision, PONDERACIONES, NOTAS_CORTE, DIC_CONST):
    notas = []
    grados = {}
    avisos = {"FASE_ACCESO": None, "FASE_ADMISION": []}

    #Calculamos Bachillerato y la Fase de Acceso

    #Calculamos la media y la nota de Bachillerato
    notas.extend(CalcularBachillerato(notas_bach))

    #Calculamos la media y la nota de los exámenes de la Fase de Acceso
    notas.extend(CalcularFaseObligatoria(acceso))

    #Calculamos la nota final de la Fase de Acceso
    notas.append(notas[1] + notas[3])

    #Comprobamos los avisos de la Fase Obligatoria
    AvisosFaseAcceso(notas[2], notas[4], DIC_CONST, avisos)

    #Si no hay avisos anteriores, continuamos
    if avisos["FASE_ACCESO"] is None:
        #Calculamos la Fase de Admisión y las carreras a las que entra

        #Preparamos las asignaturas opcionales
        opcionales = ObtenerOpcionales(acceso, admision, DIC_CONST, avisos)

        #Vamos de grado en grado
        for carrera in NOTAS_CORTE:
            grado = [None] * 4

            #Calculamos las ponderaciones de las asignaturas opcionales
            opc_carrera = ObtenerPonderaciones(opcionales, PONDERACIONES[carrera])

            #Comprobamos las matemáticas
            opc_rev = ComprobarMatematicas(opc_carrera, carrera,
                                           PONDERACIONES[carrera], avisos)

            #Extraemos las asignaturas que más ponderen
            grado[1] = ObtenerTop(opc_rev, DIC_CONST)

            #Guardamos el resto de asignaturas opcionales aparte, ordenadas de mayor
            #a menor
            grado[2] = [x for x in opc_carrera if x not in grado[1]]
            grado[2].sort(key=lambda x:x[1], reverse=True)

            grado[0] = CalcularNotaGrado(notas[4], grado[1])

            grado[3] = CompararNotasCorte(grado[0], NOTAS_CORTE[carrera])

            grados[carrera] = grado

    return notas, grados, avisos

# -------------------------------------------------------------------------------------
# Función que separa y ordena las plazas en 3 listas dependiendo de si el alumno ha
# entrado con margen, se ha quedado justo, o le ha faltado nota.
#
# Entradas: grados
# Salidas: 3 listas en formato [grado, universidad, facultad, margen]: grad_entra,
#          grad_justo, grad_fuera
# PRE: Calcular() para obtener grados
# -------------------------------------------------------------------------------------
def OrdenarPorMargen (grados):
    grad_entra = []
    grad_justo = []
    grad_fuera = []

    #Vamos de plaza en plaza
    for carrera in grados:
        for universidad, lugar in grados[carrera][3]:
            for facultad, margen in lugar:
                #Si ha entrado con margen (margen positivo)
                if(margen > 0):
                    grad_entra.append([carrera, universidad, facultad, margen])

                #Si ha entrado justo (margen 0)
                elif(margen == 0):
                    grad_justo.append([carrera, universidad, facultad, margen])

                #Si no ha entrado (margen negativo)
                else:
                    grad_fuera.append([carrera, universidad, facultad, margen])

    #Ordenamos por margen
    grad_entra.sort(key=lambda x:x[3], reverse=False)
    grad_fuera.sort(key=lambda x:x[3], reverse=True)

    return grad_entra, grad_justo, grad_fuera