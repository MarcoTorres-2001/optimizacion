# README.md

# Implementaciones de Algoritmos de Búsqueda y Agrupamiento

Este proyecto contiene distintas implementaciones en Python relacionadas con algoritmos de búsqueda heurística y técnicas de agrupamiento (*clustering*). Se incluyen variantes del algoritmo **k-medias** utilizando diferentes métricas de distancia y una implementación del algoritmo **A\*** aplicada al problema clásico del mapa de Rumania.

---

## Contenido del proyecto

```text
src/
│── A estrella.py
│── Manhattan.py
│── Minimos cuadrados.py
└── Minkowski.py
```

---

# 1. Algoritmo A\* (A estrella)

**Archivo:** `A estrella.py`

## Descripción

Implementación del algoritmo de búsqueda heurística **A\*** (*A-Star*) usando el problema clásico del **mapa de Rumania**, donde el objetivo es encontrar la mejor ruta desde una ciudad inicial hasta **Bucharest**.

El algoritmo utiliza:

- **Costo acumulado** `g(n)` → distancia recorrida desde el origen.
- **Heurística** `h(n)` → distancia lineal estimada hasta Bucharest.
- **Función de evaluación**:

```text
f(n)=g(n)+h(n)
```

El programa expande ciudades y muestra paso a paso las rutas evaluadas.

---

## Datos utilizados

### Grafo del mapa

El mapa está definido mediante un diccionario:

```python
RomMap["Ara"] = [["Sib",140],["Tim",118],["Zer",75]]
```

Formato:

```text
CiudadOrigen → [CiudadDestino, Distancia]
```

Ejemplo:

```text
Arad → Sibiu : 140 km
Arad → Timisoara : 118 km
Arad → Zerind : 75 km
```

---

### Heurística

Se usa la distancia en línea recta hacia Bucharest:

```python
sldtBuc["Ara"]=366
sldtBuc["Pit"]=98
```

Estas distancias corresponden a:

```text
h(n)
```

---

## Entrada

El programa solicita:

```text
Ciudad de partida:
```

Ejemplo:

```text
Ciudad de partida: Ara
```

---

## Ejecución

```bash
python "A estrella.py"
```

---

## Ejemplo de salida

```text
0.- Ara:0+366=366

Sib:140+253=393
Tim:118+329=447
Zer:75+374=449
```

Cada línea representa:

```text
Ciudad : distancia_acumulada + heurística = evaluación
```

---

## Consideraciones

El programa incluye validaciones para:

- Ciudad inexistente
- Caso donde origen = destino (`Buc`)
- Expansión paso a paso mediante pausas (`input()`)

---

# 2. K-medias usando distancia Manhattan

**Archivo:** `Manhattan.py`

## Descripción

Implementación del algoritmo **k-medias** utilizando la **distancia Manhattan** para calcular la cercanía entre vectores y centroides.

La distancia Manhattan se define como:

:contentReference[oaicite:0]{index=0}

También conocida como distancia *L1*.

---

## Entrada

El programa solicita:

```text
k-medias:
dimension de los vectores:
numero de vectores:
```

Después se capturan:

- Vectores
- Centroides iniciales

Ejemplo:

```text
k-medias: 2
dimension: 2
numero de vectores: 4
```

Vectores:

```text
(1,2)
(2,1)
(8,9)
(9,8)
```

Centroides:

```text
(1,1)
(8,8)
```

---

## Funcionamiento

El algoritmo:

1. Calcula distancia Manhattan.
2. Asigna vectores al centroide más cercano.
3. Genera conjuntos:

```text
X0={...}
X1={...}
```

4. Recalcula centroides:

```text
Z0=(...)
Z1=(...)
```

5. Repite iterativamente.

---

## Ejecución

```bash
python Manhattan.py
```

---

# 3. K-medias usando mínimos cuadrados

**Archivo:** `Minimos cuadrados.py`

## Descripción

Implementación de **k-medias** usando la distancia basada en **mínimos cuadrados** (distancia euclidiana al cuadrado).

La métrica utilizada es:

:contentReference[oaicite:1]{index=1}

Esta función penaliza más las diferencias grandes entre coordenadas.

---

## Funcionamiento

Proceso iterativo:

1. Calcular distancias cuadráticas.
2. Agrupar vectores.
3. Actualizar centroides.
4. Repetir.

---

## Ejecución

```bash
python "Minimos cuadrados.py"
```

---

## Ejemplo conceptual

Vectores:

```text
(1,1)
(2,2)
(8,8)
(9,9)
```

Centroides iniciales:

```text
Z0=(1,1)
Z1=(9,9)
```

Resultado esperado:

```text
X0={(1,1)(2,2)}

X1={(8,8)(9,9)}
```

---

# 4. K-medias usando distancia Minkowski

**Archivo:** `Minkowski.py`

## Descripción

Implementación de **k-medias** usando la métrica generalizada de **Minkowski**.

La distancia empleada es:

:contentReference[oaicite:2]{index=2}

Donde:

- `p = 1` → Manhattan
- `p = 2` → Euclidiana
- `p > 2` → Variantes de Minkowski

---

## Entrada adicional

El programa solicita:

```text
potencia p:
```

Ejemplo:

```text
p = 3
```

---

## Ejecución

```bash
python Minkowski.py
```

---

## Ejemplo

Entrada:

```text
k=2
d=2
n=4
p=3
```

El algoritmo agrupa vectores usando la métrica configurada.

---

# Requisitos

Python requerido:

```text
Python 3.x
```

No utiliza librerías externas.

Verificar instalación:

```bash
python --version
```

---

# Ejecución general

Desde el directorio del proyecto:

```bash
cd src
```

Ejecutar cualquiera de los algoritmos:

```bash
python "A estrella.py"

python Manhattan.py

python "Minimos cuadrados.py"

python Minkowski.py
```

---

# Observaciones

- Los programas son interactivos.
- Todos requieren captura manual de datos.
- El algoritmo A\* realiza pausas entre expansiones usando:

```python
input()
```

para visualizar el proceso paso a paso.

- Las implementaciones de k-medias recalculan centroides iterativamente mostrando el estado en cada iteración.

---

# Autor

Marco Antonio Torres Martínez

Proyecto académico orientado al estudio de:

- Algoritmos heurísticos
- Búsqueda informada
- Agrupamiento (*clustering*)
- Métricas de distancia
- Inteligencia Artificial
- Aprendizaje automático
```