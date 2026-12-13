"""
main.py - Punto de entrada del proyecto base "Mis Scripts de Python"
====================================================================

QUÉ HACE ESTE PROGRAMA
----------------------
Es el programa principal (el "main") del proyecto base de la materia.
Su trabajo es demostrar cómo se importa y usa una función propia
guardada en otro módulo: toma el texto "Hola Mundo!", le pregunta a
la función empieza_con_vocal() (que vive en
validators/string_validators.py) si empieza con vocal y muestra el
resultado por pantalla.

Como "Hola Mundo!" empieza con H, la salida es:
    El string "Hola Mundo!" NO empieza con vocal

CÓMO FUNCIONA (paso a paso)
---------------------------
1. import: "from validators.string_validators import empieza_con_vocal"
   trae solo la función que se necesita, desde el módulo
   validators/string_validators.py. Para que Python encuentre ese
   módulo, la carpeta validators es un paquete (tiene __init__.py).
2. main() define el texto de prueba y llama a empieza_con_vocal(texto).
3. Según el True/False que devuelve la función, se imprime un mensaje
   u otro (con un f-string: el texto entre { } se reemplaza por el
   valor de la variable).
4. Al final está el guardián estándar de Python:
       if __name__ == "__main__":
           main()
   __name__ es "__main__" solo cuando el archivo se ejecuta
   directamente (python main.py). Si otro archivo lo importa, su
   __name__ es el nombre del módulo y main() NO se corre solo.

PLANTILLA PARA REUTILIZAR EN EL PARCIAL
---------------------------------------
- Estructura típica de un programa de la materia:
  imports arriba -> funciones reutilizables -> main() -> guardián
  if __name__ == "__main__": main()
- Este guardián permite importar las funciones de un archivo sin que
  el programa se ejecute: clave para probar funciones sueltas.
- Para reutilizar una función de otro módulo del proyecto, seguir el
  mismo esquema: guardar la función en su archivo (ej.: validators/)
  e importarla con "from carpeta.archivo import funcion".

EJECUCIÓN
---------
    python main.py
"""

from validators.string_validators import empieza_con_vocal


# Método Principal
def main():
    # Texto de prueba que se le pasa a la función importada.
    # "Hola Mundo!" empieza con H, así que empieza_con_vocal da False.
    texto = "Hola Mundo!"

    # Se llama a la función del módulo validators y se muestra el resultado
    if empieza_con_vocal(texto):
        print(f'El string "{texto}" empieza con vocal.')
    else:
        print(f'El string "{texto}" NO empieza con vocal')


# Estándar en Python:
# - Si este archivo se está ejecutando directamente, corré main()
# - Si este archivo está siendo importado desde otro archivo, no lo ejecutes automáticamente
if __name__ == "__main__":
    main()
