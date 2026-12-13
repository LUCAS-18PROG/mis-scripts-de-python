"""
Trabajo 15 - OpenCV: Dibujar sobre una imagen con el mouse
==========================================================

QUÉ HACE ESTE PROGRAMA
----------------------
Abre una ventana con una imagen negra de 500x500 píxeles.
Al mantener apretado el botón izquierdo y arrastrar, dibuja un
rectángulo azul relleno desde el punto donde empezaste el arrastre
hasta la posición actual del mouse. Al soltar el botón, el
rectángulo queda terminado. El programa termina con la tecla ESC.

CÓMO FUNCIONA (paso a paso)
---------------------------
1. Se crea la imagen negra igual que en el Trabajo 14:
   np.zeros((500, 500, 3), dtype=np.uint8) -> 500x500, 3 canales, todo 0.
2. Se definen tres variables GLOBALES para "recordar" el arrastre:
   - dibujando (False): dice si en este momento el botón está apretado
     y estamos arrastrando. Es como un ON/OFF.
   - valor_x, valor_y (0): guardan el punto donde empezó el arrastre
     (la esquina del rectángulo). Se llaman "globales" porque la
     función dibujar() las necesita entre un evento y el siguiente:
     el arrastre dura varios eventos del mouse (bajar, mover, mover,
     soltar), y hay que acordarse de dónde empezó.
3. La función dibujar(event, x, y, etiquetas, parametros) se llama
   automáticamente ante cada evento del mouse (ver Trabajo 14) y
   trabaja como una pequeña máquina de estados:
   - EVENT_LBUTTONDOWN (apretar el botón):
       dibujando = True y se guarda (valor_x, valor_y) = (x, y).
       Todavía no se dibuja nada: ese es el punto de partida.
   - EVENT_MOUSEMOVE (mover el mouse):
       Si dibujando es True, se dibuja un rectángulo desde el punto
       guardado (valor_x, valor_y) hasta la posición actual (x, y).
       Como esto ocurre muchas veces durante el arrastre, el
       rectángulo se va "dibujando en vivo" siguiendo al mouse.
   - EVENT_LBUTTONUP (soltar el botón):
       Se dibuja el rectángulo final y dibujando vuelve a False,
       hasta el próximo arrastre.
   Detalle: cv2.rectangle(imagen, esquina1, esquina2, color, grosor)
   - esquina1 = (valor_x, valor_y), esquina2 = (x, y). No importa el
     orden: OpenCV dibuja el rectángulo entre esos dos puntos.
   - color = (255, 0, 0) en BGR => azul. grosor = -1 => relleno.
4. En main(): se crea la ventana, se conecta el callback con
   setMouseCallback y se entra en el bucle infinito de imshow +
   waitKey(10). Con ESC (27) se corta y se cierran las ventanas.

DIFERENCIA CON EL TRABAJO 14
----------------------------
- Trabajo 14: un clic = una forma terminada (un círculo por clic).
  No necesita variables globales.
- Trabajo 15: un ARRASTRE = una forma. Necesita variables globales
  para recordar el estado (dibujando) y el punto inicial entre eventos.

PLANTILLA PARA REUTILIZAR EN EL PARCIAL
---------------------------------------
Este patrón sirve para cualquier dibujo que dependa de arrastrar:

1. Crear la imagen y las variables globales de estado:
       dibujando = False
       valor_x = 0
       valor_y = 0
2. En la función callback, declarar "global dibujando, valor_x, valor_y"
   (sin eso, Python crea variables locales y no recuerda el arrastre).
3. Manejar los tres eventos en orden:
       LBUTTONDOWN -> empezar: dibujando = True, guardar (x, y)
       MOUSEMOVE   -> mientras dibujando: dibujar desde el punto guardado
       LBUTTONUP   -> terminar: dibujando = False, dibujar el final
4. Cambiar la forma usando el punto guardado y el actual:
       Línea:      cv2.line(imagen, (valor_x, valor_y), (x, y), color, grosor)
       Rectángulo: cv2.rectangle(imagen, (valor_x, valor_y), (x, y), color, -1)
       Círculo:    cv2.circle(imagen, (x, y), radio, color, -1)
5. Recordar: colores en BGR, grosor -1 = relleno, y cerrar con ESC +
   cv2.destroyAllWindows() como en el Trabajo 14.

EJECUCIÓN
---------
    python opencv/15_opencv_dibujar_sobre_una_imagen_con_el_mouse.py
"""

# Importar librerías
import cv2
import numpy as np

# Definimos variables globales: recuerdan el estado del arrastre
# entre un evento del mouse y el siguiente
dibujando = False  # True mientras el botón izquierdo está apretado
valor_x = 0        # coordenada x donde empezó el arrastre actual
valor_y = 0        # coordenada y donde empezó el arrastre actual

# Definir una imagen de color negro (500x500, 3 canales, todo en 0)
imagen = np.zeros((500, 500, 3), dtype=np.uint8)


# Definir la función para dibujar con el mouse
# event: evento que se produce al apretar el mouse
# x,y: coordenadas donde se produjo el evento
def dibujar(event, x, y, etiquetas, parametros):
    # Sin "global", las asignaciones serían locales y el arrastre
    # no se podría recordar entre eventos
    global dibujando, valor_x, valor_y

    if event == cv2.EVENT_LBUTTONDOWN:
        dibujando = True  # Porque estamos empezando a dibujar
        valor_x = x       # guardar el punto de partida del rectángulo
        valor_y = y
    elif event == cv2.EVENT_MOUSEMOVE:
        if dibujando == True:
            # Dibujar en vivo: rectángulo desde el punto guardado
            # hasta la posición actual del mouse
            cv2.rectangle(imagen, (valor_x, valor_y), (x, y), (255, 0, 0), -1)
    elif event == cv2.EVENT_LBUTTONUP:
        dibujando = False  # soltamos el botón: termina el arrastre
        # Dibujar el rectángulo final, de la esquina guardada a la actual
        cv2.rectangle(imagen, (valor_x, valor_y), (x, y), (255, 0, 0), -1)


# Método Principal
def main():
    # Conectar la imagen de color negro con la función que dibuja:
    # se crea la ventana y se registra dibujar() como su callback de mouse
    cv2.namedWindow(winname='mi_imagen')
    cv2.setMouseCallback('mi_imagen', dibujar)

    # Mostrar la imagen de color negro en un Bucle Infinito
    while True:
        cv2.imshow('mi_imagen', imagen)

        # Romper el Bucle Infinito: si cv2 espera 10 milisegundos y además apretamos la tecla ESC
        if cv2.waitKey(10) & 0xFF == 27:
            break

    # Cerramos todas las ventanas
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
