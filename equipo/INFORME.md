# Informe del equipo: archipielago

Integrantes: 
- Miguel Ángel Marín Castillo  
- Andrés Felipe Chima Vega    
- James Samuel Barrera	Rojas 
- Santiago Ocampo Arias

## 1. El mundo

* **Estado:** Es un diccionario `{'puentes': {...}}` que guarda las decisiones tomadas hasta el momento, asociando cada par de islas decidido con la cantidad de puentes tendidos entre ellas (`0`, `1` o `2`).
* **Decision:** Consiste en elegir un par de islas vecinas que se ven en linea recta y asignar cuantos puentes se tienden entre ellas (`0`, `1` o `2`).
* **Reglas del mundo:**
  1. Cada isla debe tener exactamente tantos puentes como indica su numero.
  2. Los puentes van en linea recta (horizontal o vertical) entre dos islas que se ven sin otras islas en medio.
  3. Entre dos islas hay a lo sumo dos puentes.
  4. Ningun puente puede cruzarse con otro.
  5. Todas las islas deben quedar conectadas formando un unico grupo.
* **Ejemplo del nivel 1:** El juego inicia con el estado `{'puentes': {}}`. La primera decision evalua el par entre las islas `(1, 1)` y `(1, 3)` con tres opciones (`0`, `1` o `2` puentes). Si el agente decide poner `0` puentes (`(0, 0)`), avanza al estado `{'puentes': {0: 0}}`; sin embargo, como la isla `(1, 1)` pide 3 puentes y su unica otra vecina `(4, 1)` admite maximo 2, en el siguiente paso rompe la primera regla (`a la isla (1, 1) le faltan puentes y ya no le quedan vecinas`).

## 2. El árbol a mano

![Árbol del nivel 1 - parte A](arbol_nivel1_a.jpg)
![Árbol del nivel 1 - parte B](arbol_nivel1_b.jpg)

Nodos sin contar la raiz: 16 (frente a los 16 pasos de la generacion 2 en el nivel 1). Equis dibujadas: 32 (frente a los 32 tropiezos de la generacion 2 en el nivel 1).

## 3. Las reglas

**Regla 1.** Si despues de tomar la decisión, a alguna de las dos islas del par le faltan más puentes de los que puede recibir en sus pares aún no decididos (contando máximo 2 puentes por cada par libre), entonces esa decisión no lleva a ninguna solución.

Por que es verdadera: Entre cualquier par de islas visibles se pueden tender como maximo 2 puentes. Si los puentes que ya tiene una isla mas los de la decision actual, sumados al doble de sus pares libres restantes, son menores que el numero que pide esa isla, ninguna combinacion futura de decisiones podra completar la cantidad de puentes exigida.

En el nivel 3 hace 59 podas y evita 22 pasos y 103 tropiezos de la generacion 2.

**Regla 2.** Si al sumar los puentes de la decisión actual a los puentes que ya tiene alguna de las dos islas del par se supera la cantidad que pide esa isla, entonces esa decisión no lleva a ninguna solución.

Por que es verdadera: A medida que el agente avanza en el arbol de busqueda solo se agregan puentes y nunca se retiran, y cada isla debe terminar con exactamente el numero de puentes indicado. Si ya se excede ese limite, ninguna decision posterior podra reducir la suma para hacerla valida.

En el nivel 3 hace 34 podas y evita 0 pasos y 34 tropiezos de la generacion 2. Juntas en el nivel 3 hacen 89 podas y evitan 22 pasos y 133 tropiezos.

## 4. La tabla

```text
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
```
**Qué muestran los números:**

En los cuatro niveles, las tres generaciones encuentran exactamente la misma solucion (1 en cada nivel). Mientras la Generacion 1 crece muy rapido hasta casi 800 mil pasos en el nivel 4, la Generacion 2 recorta ese trabajo al revisar despues de cada decision. Finalmente, la Generacion 3 (calculador) elimina por completo los tropiezos en los niveles 1 y 2, y los reduce de 134 a 1 en el nivel 3 y de 214 a 2 en el nivel 4 gracias a las podas.

## 5. Lo que salió mal

Un error del equipo puede ser basicamente en el versionado del proyecto usando github, ya que desde la segunda semana tuvimos problemas para hacer un simple pull y traer la informacion actualizada por nosotros, ademas tambien tuvimos un incoveniente de comunicacion, ya que nos paso varias veces que dos personas haciamos cambios en el mismo archivo y al mismo tiempo, lo que generaba que github descartara uno de los cambios ya que habia un archivo ya cargado en el merge. Estos errores los notamos cuando terminabamos las semanas y queriamos subir los cambios al repositorio. La manera de solucionarlo fue muy sencilla, la del primer pull simplemente era usar otro comando aparte del pull que era: git pull origin main que basicamente lo que hace es apuntar la traida de cambios del repositorio clonado, puesto que al ser un fork el main principal apunta al reepositorio del profesor, y en el segundo error simplemente optamos por hacer los cambios en un unico dispositivo y para poder seguir trayendo los cambios simplemente usamos unos comandos que nos permitian borrar lo que estaba guardado en el commit y asi poder hacer el pull normalmente.