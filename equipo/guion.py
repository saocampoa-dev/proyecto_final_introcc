# guion.py  ---  lo que dice el narrador de la pelicula
#
# Vacio por ahora: el guion se escribe en la semana 4. El modelo esta en
# ejemplo_cueva/guion.py. NIVEL es el nivel de la pelicula.
NIVEL = 2
GUION = [
    (1, 0, "Vas a ciegas: tiendes todos los puentes posibles y solo al final revisas si rompiste alguna regla."),
    (1, 9, "Ocho decisiones tomadas y apenas ahora notas que a la primera isla le faltaron puentes."),
    (1, 1300, "Se acabó el tiempo de este capítulo y ni siquiera llegaste a la solución por ir sin revisar."),
    (2, 0, "Segunda generación: ahora revisas después de cada decisión y retrocedes apenas algo falla."),
    (2, 2, "Mismo error del inicio, pero lo detectas en el segundo evento y te devuelves de inmediato."),
    (2, 70, "Encontraste los trece puentes en el evento setenta. Ahora sigues buscando por si hay otra solución."),
    (3, 0, "Tercera generación: calculas si alcanzan las vecinas libres y vigilas el límite antes de tender puentes."),
    (3, 2, "Primera poda: si no conectas esas islas, a una no le alcanzan las vecinas restantes para completar sus puentes."),
    (3, 19, "Segunda poda: agregar esos puentes pasaría el límite que pide la isla, así que ni lo intentes."),
    (3, 46, "Solución en el evento cuarenta y seis, veinticuatro eventos antes y sin un solo tropiezo."),
]
