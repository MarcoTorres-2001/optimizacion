import math

# Mapa de romania como un diccionario con listas de listas, las listas internas son [Ciudad, Distancia]
RomMap = {}
RomMap["Ara"] = [["Sib", 140], ["Tim", 118], ["Zer", 75]]
RomMap["Buc"] = [["Fag", 211], ["Giu", 90], ["Pit", 101], ["Urz", 85]]
RomMap["Cra"] = [["Dob", 120], ["Pit", 138], ["Rim", 146]]
RomMap["Dob"] = [["Meh", 75], ["Cra", 120]]
RomMap["Efo"] = [["Hir", 86]]
RomMap["Fag"] = [["Buc", 211], ["Sib", 99]]
RomMap["Giu"] = [["Buc", 90]]
RomMap["Hir"] = [["Efo", 86], ["Urz", 98]]
RomMap["Ias"] = [["Nea", 87], ["Vas", 92]]
RomMap["Lug"] = [["Meh", 70], ["Tim", 111]]
RomMap["Meh"] = [["Dob", 75], ["Lug", 70]]
RomMap["Nea"] = [["Ias", 87]]
RomMap["Ora"] = [["Sib", 151], ["Zer", 71]]
RomMap["Pit"] = [["Buc", 101], ["Cra", 138], ["Rim", 97]]
RomMap["Rim"] = [["Cra", 146], ["Pit", 97], ["Sib", 80]]
RomMap["Sib"] = [["Ara", 140], ["Fag", 99], ["Ora", 151], ["Rim", 80]]
RomMap["Tim"] = [["Ara", 118], ["Lug", 111]]
RomMap["Urz"] = [["Buc", 85], ["Hir", 98], ["Vas", 148]]
RomMap["Vas"] = [["Ias", 92], ["Urz", 142]]
RomMap["Zer"] = [["Ara", 75], ["Ora", 71]]

#Diccionario de distancias lineales
sldtBuc = {}
sldtBuc["Ara"] = 366
sldtBuc["Buc"] = 0
sldtBuc["Cra"] = 160
sldtBuc["Dob"] = 242
sldtBuc["Efo"] = 161
sldtBuc["Fag"] = 178
sldtBuc["Giu"] = 77
sldtBuc["Hir"] = 151
sldtBuc["Ias"] = 226
sldtBuc["Lug"] = 244
sldtBuc["Meh"] = 241
sldtBuc["Nea"] = 234
sldtBuc["Ora"] = 380
sldtBuc["Pit"] = 98
sldtBuc["Rim"] = 193
sldtBuc["Sib"] = 253
sldtBuc["Tim"] = 329
sldtBuc["Urz"] = 80
sldtBuc["Vas"] = 199
sldtBuc["Zer"] = 374

cdExp = [] # Ciudades expandidas
expact = [] # Ciudades terminales de la expansión más reciente
rutas = [] # Lista de todas las rutas posibles
start = input("Ciudad de partida: ") #Se lee la ciudad de inicio

#Control para si se quiere ir de Bucharest a Bucharest
if start == "Buc":
    print("La partida y el destino son iguales (Bucharest)")
    exit(0)

#Control en caso de ingresar como inicio una ciudad que no existe
try:
    RomMap[start]
except KeyError:
    print("La ciudad que ingresó no existe")
    exit(1)

acum = 0 #Distancia acumulada o recorrida
dl = 0 #Distancia lineal a Bucharest
sum = 0 #Suma de acumulada más lineal

#Una vez controlados los casos anteriores debe tener por lo menos 1 nivel de profundidad, y conocemos ya todo lo que necesitamos para mostrar el nivel 0
print("0.-\t" + start + ":0+" + str(sldtBuc[start]) + "=" + str(sldtBuc[start]))

input() #input() para generar pausas entre cada paso

ncdexp = 0 #Número de ciudades terminales que se obtuvieron al expandir

#Se inicializa el primer paso
for n in range(0, len(RomMap[start]), 1): #Se recorren todas las ciudades vecinas de la ciudad inicial
    dl = sldtBuc[RomMap[start][n][0]] #Se obtiene la distancia lineal de cada ciudad vecina
    acum = RomMap[start][n][1] #Se obtiene la distancia acumulada
    sum = acum + dl #Se calcula la suma
    rutas.append([acum, dl, sum, [start, RomMap[start][n][0]]]) #La lista de rutas contiene [DistAcumula, DistLineal, Suma, [Lista de ciudades que recorre la ruta]]
    expact.append([acum, dl, sum, RomMap[start][n][0]]) #Similar a la anterior pero sólo almacena las ciudades que se obtuvieron al expandir la ciudad de inicio (no la ruta completa)
    ncdexp = ncdexp + 1 #Contador para conocer cuantas ciudades se obtuvieron al expandir

cdExp.append(start) #Se agrega la ciudad de inicio a las ciudades expandidas

""" 'niv' es una lista cuya dimensión es la de los niveles de la gráfica
Cada nivel tiene un numero determinado de ciudades (1 para el nivel 0)
De cada ciudad se almacena cierta información [NombreyValores, Suma, Posición, Hijos(Ramas)]
Como se está iniciando sabemos que el acumulado es 0, la suma es igual a la distancia lineal y la ciudad de inicio está dada por la entrada
(Partiendo de la premisa de que la Suma obtenida en cada ruta es unica, más adelante se usará como identificador)"""
niv = [[[start + ":0" + "+" + str(sldtBuc[start]) + "=", sldtBuc[start], ncdexp, ncdexp]]]

"""Por cada ciudad que se expande se insertan un par de diagonales [Diagonal, Posición]
Las diagonales también aparecen por niveles, y debe haber un nivel menos que en los niveles de las ciudades"""
diag = [[["/\t", 1],["      \\", ncdexp * 2]]]

niv.append([]) #Se agrega una lista para las ciudades del siguiente nivel
"""El siguiente nivel contiene listas de ciudades con la misma información [NombreyValores, Suma, Posición, Hijos(Ramas)]
pero esta vez se obtiene de la lista de ciudades obtenidas al expandir"""
for n in range(0, ncdexp, 1): 
    niv[1].append([expact[n][3] + ":" + str(expact[n][0]) + "+" + str(expact[n][1]) + "=", expact[n][2], 2 * n + 1, 0])

seg = 1

while (seg == 1): # Ciclo infinito
    print("-----------------------------------------------------------------------------------------------------------------------------------------")
    print("Se expandio: " + cdExp[-1] + "\n") #Se indica la ciudad que será expandida
    nomMin = rutas[0][-1][-1] #Nombre de la terminal de la ruta con distancia minima (Se inicializa por default, el valor no importa)
    valMin = rutas[0][2] #Valor de la distancia minima (Se inicializa por default, el valor no importa)
    indx = 0 #Se almacenará el indice de la ruta con distancia mínima
    for n in range(0, len(rutas), 1): #Se recorren todas las rutas
        if (rutas[n][2] < valMin): #Se compara si se debe actualizar la ruta con distancia minima
            nomMin = rutas[n][-1][-1]
            valMin = rutas[n][2]
            indx = n
    
    print("0.-\t" + str("\t" * (niv[0][0][2] - 1)) + niv[0][0][0] + str(niv[0][0][1])) #Se imprime el nivel 0
    for n in range(1, len(niv), 1): #Se imprimen las ciudades y las diagonales
        for m in range(0, len(diag[n - 1]), 1):
            if(m == 0): #Si se mostrara la primer diagonal de cada nivel el numero de tabuladores (\t) que se insertara está dado puramente por su posición
                print(str("\t" * diag[n - 1][m][1]) + diag[n - 1][m][0], end="") # print(Texto, end="") para quitar el salto de linea implicito
            else: #Si no es la primer diagonal el numero de tabuladores (\t) que se insertara es la diferencia de las posiciones de la diagonal acual con la anterior
                print(str("\t" * (diag[n - 1][m][1] - diag[n - 1][m - 1][1] - 1)) + diag[n - 1][m][0], end="")
        print()#Como se han eliminado los saltos de linea implicitos, cada que se termina de imprimir un nivel ahora sí se debe dar un salto de línea
        for m in range(0, len(niv[n]), 1): #Lo mismo que con las diagonales
            if(m == 0):
                print(str(n) + ".-" + str("\t" * niv[n][m][2]) + niv[n][m][0] + str(niv[n][m][1]) + "\t", end="") #Aquí también se muestra el nivel al inicio de cada renglón
            else:
                print(str("\t" * (niv[n][m][2] - niv[n][m - 1][2] - 2)) + niv[n][m][0] + str(niv[n][m][1]) + "\t", end="")
        print()
#NOTA: Multiplicar una cadena por un número N hará que la cadena se muestre N veces
    
    input() # Pausa para mostrar el siguinete paso
    
    for n in range(0, len(rutas), 1): #Si la ruta minima llega a Bucharest se termina la ejecución
        if (rutas[n][2] == valMin and nomMin == "Buc" ):
            print("Ruta minima:", rutas[n][3])
            print("Costo:", rutas[n][0])
            exit(0)
    
    rpb = [] #Lista para obtener el identificador de la(s) ciudades terminales repetidas (inicialmente está vacía)
    for n in range(0, len(rutas), 1): #Se recorrerán las rutas para ver si alguna se debe eliminar
        if (n > len(rutas) - 1): #Como la dimension de la lista de rutas disminuirá si alguna ruta se elimina se implementa esta condición
            break

        ver = rutas[n][-1][-1] #'ver' almacena una a una las ciudades terminales de cada ruta
        for m in range(0, len(rutas), 1): #Se compará cada una con todas las demás
            #Como se volverá a recorrer toda la lista se controla el caso en que se compare con sí misma, se buscan rutas con la misma ciudad terminal
            if (n != m and ver == rutas[m][-1][-1]):
                if rutas[n][0] < rutas[m][0]: #Si es que se encuentran terminales repetidas se determina cuál es mayor
                    rpb.append(rutas[m][2]) #Se almacena la suma de distancias, que se usa como identificador
                    rutas.pop(m) #Se borra de la lista de rutas
                else:
                    rpb.append(rutas[m][2])
                    rutas.pop(n)
    
    if(len(rpb) > 0): #Si la lista de rutas por borrar no está vacía se modificará una ciudad en la lista de niveles
        for p in range (0, len(rpb), 1): #Recurdar que podría haber más de una ciudad por borrar, así que se tienen que buscar todas
            for n in range(0, len(niv), 1): #Se recorrera cada nivel
                for m in range(0, len(niv[n]), 1): #Se recorreran las ciudades de cada nivel
                    if(niv[n][m][1] == rpb[p]): #Se compara la suma en la lista de ciudades con la de ciudades que se deben borrar
                        niv[n][m][0] = " ≡ " + niv[n][m][0][3:] #Se cambia el nombre de la ciudad por un signo de tierra (aun se mostraran las distancias en la gráfica)

    expact = [] #Se vacía la lista de ciudades obtenidas al expandir (procederemos a la siguiente expansión)
    nivcdexp = -1 #Se inicializa en -1 el nivel donde se insertarán las ciudades que se obtengan al expandir
    ncdexp = 0 #Se reinicia en 0 el número de ciudades obtenidas al expandir
    """Se obtienen los mismos valores de distancias, pero ahora obtenidos con el nombre de la ciudad terminal de la ruta con valor minimo
    Se realizara la expanción de ciudades con dichos valores"""
    for n in range(0, len(RomMap[nomMin]), 1):
        if RomMap[nomMin][n][0] not in cdExp:
            dl = sldtBuc[RomMap[nomMin][n][0]]
            acum = rutas[indx][0] + RomMap[nomMin][n][1]
            sum = acum + dl
            rutas.append([acum, dl, sum, rutas[indx][3]+[RomMap[nomMin][n][0]]])
            expact.append([acum, dl, sum, RomMap[nomMin][n][0]])
            nivcdexp = len(rutas[-1][3]) - 1 #Como 'lista.append()' inserta la entrada al final, la dimensión de las lista de ciudades que conforman la ruta menos uno es el nivel en que se insertarán las ciudades obtenidas al expandir
            ncdexp = ncdexp + 1
    cdExp.append(nomMin)

    if(nivcdexp != -1): #Verifica si al expandir se amplió por lo menos una ciudad (recordar que una ciudad podría llegar sólo a ciudades que ya fueron expandidas)
        pp = 0 #Guarda la posición de la ciudad que se expandirá
        for n in range(1, len(niv), 1): #Se recorren los niveles
            for m in range(0, len(niv[n]), 1): #Se recorren las ciudades de cada nivel
                if(valMin == niv[n][m][1]): #Se busca la ciudad con la distancia minima
                    pp = niv[n][m][2] #Se almacena su posición
                    niv[n][m][3] = ncdexp #Se actualiza su numero de Hijos(Ramas)
        if(len(niv) - 1 < nivcdexp): #Se verifica si al realizar la inserción se hizo necesario insertar un nuevo nivel (Recordar que una expanción no necesariamente implica agregar niveles)
            niv.append([])
            diag.append([])
        pf = 0 #Se guardará la posición de ultimo Hijo(Rama) de cada ciudad (Sólo para las que tengan)
        for n in range(0, len(expact), 1):
            """Antes se expandió la lista de rutas pero no la lista de niveles que muestra el recorrido gráfico
            así que se usa el valor del nivel en que se insertan las ciudades expandidas 'nivcdexp'
            y la lista de ciudades que se pbtuvieron al expandir 'expact' obtenidas previamente para expandir la lista gráfica"""
            niv[nivcdexp].append([expact[n][3] + ":" + str(expact[n][0]) + "+" + str(expact[n][1]) + "=", expact[n][2], pp + 2 * n, 0])
            pf = pp + 2 * n #Se calcula la posición de cada hijo, pero como el valor se actualiza en cada iteración, al final almacenará sólo el del final
        #Se insertan el par de diagonales correspondientes a la expansión
        diag[nivcdexp - 1].append(["/\t", pp])
        diag[nivcdexp - 1].append(["       \\", pf + 1])
        
        #Como 'lista.append()' inserta al final se deben ordenar las ciudades de cada nivel por su posición (se usa metodo burbuja)
        for n in range(0, len(niv), 1):
            if (len(niv[n]) > 1):
                for m in range(0, len(niv[n]), 1):
                    for p in range(0, len(niv[n]) - 1, 1):
                        if(niv[n][p][2] > niv[n][p + 1][2]):
                            aux = niv[n][p]
                            niv[n][p] = niv[n][p + 1]
                            niv[n][p + 1] = aux
        #Lo mismo, pero con las diagonales (ordenamiento burbuja por posiciones)
        for n in range(0, len(diag), 1):
            for m in range(0, len(diag[n]), 1):
                for p in range(0, len(diag[n]) - 1, 1):
                    if(diag[n][p][1] > diag[n][p + 1][1]):
                        aux = diag[n][p]
                        diag[n][p] = diag[n][p + 1]
                        diag[n][p + 1] = aux

        nh = 0 #Se almacenará el numero de hijos(ramas) de cada ciudad
        for n in range(len(niv) - 1, -1, -1): #Se recorren los niveles de fin a inicio
            hacum = 0 #Variable para obtener el acumulado de hijos(ramas) de cada nivel
            for m in range(0, len(niv[n]), 1): #Se recorreran las ciudades de cada nivel
                nh = niv[n][m][3] #Se obtiene el numero de hijos de cada ciudad que se recorre
                ri = False #Se inicialisa el falso la condición 'ri' (Recien Insertado)
                for p in range(0, len(expact), 1): #Se recorre la lista que contiene las ciudades terminales obtenidas de la ultima expansión
                    if(niv[n][m][1] == expact[p][2]): #Se compara el valor de su distancia con el de la ciudad que se está explorando en la gráfica
                        ri = True #Si coinciden implica que la ciudad recien se inserto
                if(pp <= niv[n][m][2] and not ri):
                    """Las ciudades cuya posición gráfica se encuentre igual o despues de la de la ciudad que se expandió
                    deben actualizar su posición, excepto por las que recien se expandieron porque esas posiciones ya fueron calculadas"""
                    if(nh == 0): #Si no tiene hijos(ramas) es una ciudad terminal
                        niv[n][m][2] = niv[n][m][2] + (ncdexp - 1) * 2 #Si es terminal se desplaza el numero de ciudades obtenidas al expandir menos uno, y todo esto por dos
                    else:
                        if(nh == 1):
                            niv[n][m][2] = niv[n + 1][hacum][2] #Si tiene un sólo hijo(rama) su nueva posición será la misma que la de dicho hijo(rama)
                        else:#En caso de tener más de un hijo la posición se actualiza como un valor intermedio entre la posicion del ultimo hijo y del primero
                            niv[n][m][2] = math.floor((niv[n + 1][hacum + nh - 1][2] - niv[n + 1][hacum][2])/2) + niv[n + 1][hacum][2]
                hacum = hacum + nh #Se suma el numero de hijos de esta ciudad al acumulado del nivel

        nh = 0 #Se reinicia el numero de hijos
        for n in range(0, len(niv), 1): #Se recorren los niveles
            hacum = 0 #Se reinicia el acumulador de hijos por nivel
            p = 0 #Variable para indexar la lista de diagonales (también se reinicia en cada nivel)
            for m in range(0, len(niv[n]), 1): #Se recorren las ciudades de cada nivel
                nh = niv[n][m][3] #Se obtiene el numero de hijos para cada ciudad
                if(nh > 0): #Hay un par de diagonales por cada ciudad con hijos para cada nivel
                    diag[n][p][1] = niv[n + 1][hacum][2] #La posición de la diagonal que abre es igual a la del primer hijo
                    diag[n][p + 1][1] = niv[n + 1][hacum + nh - 1][2] + 1 #La posición de la diagonal que cierra debe ser igual a la de el último hijo más uno
                    p = p + 2 #Se incrementa en 2 unidades (los de las dos diagonales) el indice de la lista de diagonales
                hacum = hacum + nh
    
    rutas.pop(indx) #Se elimina la ruta con valor minimo antes de ser expandida, para dejar sólo las que ya se expandieron
