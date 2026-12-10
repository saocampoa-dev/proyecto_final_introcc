# Informe del equipo: archipielago

Integrantes: [Nombres completos de los integrantes del equipo]

## 1. El mundo

* **Estado:** Es un diccionario `{'puentes': {...}}` que guarda las decisiones tomadas hasta el momento, asociando cada par de islas decidido con la cantidad de puentes tendidos entre ellas (`0`, `1` o `2`).
* **Decisión:** Consiste en elegir un par de islas vecinas que se ven en línea recta y asignar cuántos puentes se tienden entre ellas (`0`, `1` o `2`).
* **Reglas del mundo:**
  1. Cada isla debe tener exactamente tantos puentes como indica su número.
  2. Los puentes van en línea recta (horizontal o vertical) entre dos islas que se ven sin otras islas en medio.
  3. Entre dos islas hay a lo sumo dos puentes.
  4. Ningún puente puede cruzarse con otro.
  5. Todas las islas deben quedar conectadas formando un único grupo.

## 2. El árbol a mano

![Árbol del nivel 1 - parte A](arbol_nivel1_a.jpg)
![Árbol del nivel 1 - parte B](arbol_nivel1_b.jpg)

Nodos sin contar la raíz: 16. Pasos de la generación 2 en el nivel 1: 16.   

## 3. Las reglas

**Regla 1.** Si después de tomar la decisión, a alguna de las dos islas del par le faltan más puentes de los que puede recibir en sus pares aún no decididos (contando máximo 2 puentes por cada par libre), entonces esa decisión no lleva a ninguna solución.

Por qué es verdadera: Entre cualquier par de islas visibles se pueden tender como máximo 2 puentes. Si los puentes que ya tiene una isla más los de la decisión actual, sumados al doble de sus pares libres restantes, son menores que el número que pide esa isla, ninguna combinación futura de decisiones podrá completar la cantidad de puentes exigida.

En el nivel 3 hace [59] podas y evita [22] pasos y [103] tropiezos de la generación 2.

**Regla 2.** Si al sumar los puentes de la decisión actual a los puentes que ya tiene alguna de las dos islas del par se supera la cantidad que pide esa isla, entonces esa decisión no lleva a ninguna solución.

Por qué es verdadera: A medida que el agente avanza en el árbol de búsqueda solo se agregan puentes y nunca se retiran, y cada isla debe terminar con exactamente el número de puentes indicado. Si ya se excede ese límite, ninguna decisión posterior podrá reducir la suma para hacerla válida.

En el nivel 3 hace [34] podas y evita [0] pasos y [34] tropiezos de la generación 2. (Juntas en el nivel 3 hacen [89] podas y evitan [22] pasos y [133] tropiezos).

## 4. La tabla

Corriendo las tres generaciones en los cuatro niveles. Puede tardar hasta un minuto...
nivel  generacion                   soluciones    pasos  tropiezos   deduce   poda
1      Generación 1 · a ciegas               1     1092        728        0      0
1      Generación 2 · con hilo               1       16         32        0      0
1      Generación 3 · calculador             1        8          0        0     16
2      Generación 1 · a ciegas               1     9840       6560        0      0
2      Generación 2 · con hilo               1       30         60        0      0
2      Generación 3 · calculador             1       15          0        0     30
3      Generación 1 · a ciegas               1   265719     177146        0      0
3      Generación 2 · con hilo               1       67        134        0      0
3      Generación 3 · calculador             1       45          1        0     89
4      Generación 1 · a ciegas               1   797160     531440        0      0
4      Generación 2 · con hilo               1      107        214        0      0
4      Generación 3 · calculador             1       53          2        0    104
Guardada en equipo/tabla.txt (4 segundos).