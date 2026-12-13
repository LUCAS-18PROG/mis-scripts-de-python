"""
validators/string_validators.py - Validadores de strings
==========================================================

QUÉ HACE ESTE MÓDULO
--------------------
Guarda funciones reutilizables que validan textos (strings).
Este módulo pertenece al proyecto base y sirve de ejemplo de cómo
organizar funciones propias: cada validación es una función que
recibe un texto y devuelve True o False, para que cualquier otro
archivo del proyecto la importe y la use (como hace main.py con
empieza_con_vocal).

FUNCIÓN QUE CONTIENE
--------------------
empieza_con_vocal(texto):
    Devuelve True si el texto empieza con una vocal (a, e, i, o, u,
    en mayúscula o minúscula) y False en cualquier otro caso.
    También devuelve False si el dato no es un string o si el texto
    está vacío. Ver su documentación completa en la propia función.

PLANTILLA PARA REUTILIZAR EN EL PARCIAL
---------------------------------------
Para agregar un validador nuevo (por ejemplo, "termina_en_vocal" o
"tiene_una_sola_palabra") en este mismo módulo:

1. Definir una función que reciba el texto y devuelva True/False.
2. Validar primero el tipo de dato con isinstance(texto, str):
   si no es un string, devolver False sin seguir (evita errores).
3. Limpiar el texto con texto.strip() si hace falta (saca los
   espacios del principio y del final).
4. Chequear el caso vacío ("") antes de indexar texto[0], porque
   si el string está vacío, texto[0] da un IndexError.
5. Devolver el resultado de la comparación (True o False).
6. Documentar la función con un docstring como el de abajo:
   qué devuelve, qué recibe y qué devuelve en cada caso.
7. Para usarla desde otro archivo del proyecto:
       from validators.string_validators import nombre_de_la_funcion
"""


def empieza_con_vocal(texto):
    """
    Devuelve True si el texto empieza con una vocal.
    Devuelve False si no es un string o si está vacío.
    Parámetros:
    texto (str): texto a evaluar
    Retorna:
    bool: True si empieza con vocal, False en caso contrario
    """
    # Paso 1: si lo que llegó no es un string, no se puede evaluar.
    # Se devuelve False directamente para no romper el programa.
    if not isinstance(texto, str):
        return False

    # Paso 2: sacar los espacios del principio y del final.
    # Así, "  hola" se evalúa por la H y no por el espacio.
    texto = texto.strip()

    # Paso 3: si quedó vacío (""), no hay primera letra para mirar.
    # Esto evita el error IndexError al hacer texto[0].
    if texto == "":
        return False

    # Paso 4: tomar la primera letra. texto[0] es el primer carácter
    # (en Python, las letras se numeran desde el 0).
    primera_letra = texto[0]

    # Paso 5: devolver True solo si esa letra es una vocal.
    # "aeiouAEIOU" contiene todas las vocales, mayúsculas y minúsculas.
    return primera_letra in "aeiouAEIOU"
