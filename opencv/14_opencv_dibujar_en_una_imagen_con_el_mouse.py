"""
Trabajo 14 - OpenCV: Dibujar en una imagen con el mouse
=======================================================

QUÉ HACE ESTE PROGRAMA
----------------------
Abre una ventana con una imagen negra de 500x500 píxeles.
Cada vez que hacés clic izquierdo con el mouse sobre la imagen,
dibuja un círculo azul relleno (radio 50) centrado en ese punto.
El programa termina cuando apretás la tecla ESC.

CÓMO FUNCIONA (paso a paso)
---------------------------
1. Se crea la imagen con numpy:
   - np.zeros((500, 500, 3), dtype=np.uint8) crea una matriz de ceros.
   - (500, 500, 3) = 500 filas (alto) x 500 columnas (ancho) x 3 canales.
   - Como todos los valores son 0, la imagen se ve completamente negra.
   - np.uint8 es el tipo de dato que usa OpenCV para las imágenes.
2. En main() se crea la ventana con cv2.namedWindow('mi_imagen').
3. cv2.setMouseCallback conecta esa ventana con la función dibujar():
   a partir de ese momento, OpenCV llama a dibujar() automáticamente
   cada vez que ocurre un evento del mouse sobre la ventana.
4. La función dibujar() recibe (event, x, y, etiquetas, parametros):
   - event: qué pasó con el mouse (ej.: cv2.EVENT_LBUTTONDOWN = clic
     izquierdo apretado).
   - x, y: coordenadas del punto donde ocurrió el evento.
   - etiquetas y parametros: no se usan en este trabajo, pero la
     función siempre los recibe (así los exige OpenCV).
5. Si el evento es el clic izquierdo, se dibuja con cv2.circle():
   - cv2.circle(imagen, centro, radio, color, grosor)
   - centro = (x, y), o sea el punto del clic.
   - radio = 50 píxeles.
   - color = (255, 0, 0). OJO: en OpenCV el color es BGR, no RGB.
     (255, 0, 0) significa Azul=255, Verde=0, Rojo=0 => color azul.
   - grosor = -1 significa relleno completo (sin -1 sería solo el borde).
6. El programa queda en un bucle infinito mostrando la imagen con
   cv2.imshow(). Como dibujar() modifica la misma variable "imagen",
   cada círculo nuevo se suma a los anteriores.
7. cv2.waitKey(10) espera 10 milisegundos por una tecla y permite que
   la ventana se actualice. Si la tecla es ESC (código 27), se corta
   el bucle con break y se cierran todas las ventanas.

PLANTILLA PARA REUTILIZAR EN EL PARCIAL
---------------------------------------
Este es el patrón básico para dibujar con el mouse. Para adaptarlo:

- Cambiar la forma: reemplazar cv2.circle por otra función de dibujo:
    * Línea:     cv2.line(imagen, punto1, punto2, color, grosor)
    * Rectángulo: cv2.rectangle(imagen, esquina1, esquina2, color, grosor)
    * Texto:     cv2.putText(imagen, texto, (x, y), fuente, escala, color, grosor)
- Cambiar el evento: usar otro valor de event, por ejemplo
  cv2.EVENT_RBUTTONDOWN (clic derecho) o cv2.EVENT_MOUSEMOVE (movimiento).
- Cambiar el dibujo según el clic: podés guardar el primer clic en una
  variable (como en el Trabajo 15) y dibujar recién con el segundo clic.
- Cambiar el tamaño: modificar (500, 500, 3) al crear la imagen.
- Cambiar los colores: recordar que es BGR -> (0, 0, 255) es rojo,
  (0, 255, 0) es verde, (255, 0, 0) es azul, (255, 255, 255) es blanco.
- Terminar siempre con la misma estructura:
  while True -> imshow -> waitKey esperando la tecla ESC -> break
  y al final cv2.destroyAllWindows().

EJECUCIÓN
---------
    python opencv/14_opencv_dibujar_en_una_imagen_con_el_mouse.py
"""

# Importar librerías
import cv2
import numpy as np

# Definir una imagen de color negro (500x500, 3 canales, todo en 0)
imagen = np.zeros((500, 500, 3), dtype=np.uint8)


# Definir la función para dibujar con el mouse
# event: evento que se produce al apretar el mouse
# x,y: coordenadas donde se produjo el evento
def dibujar(event, x, y, etiquetas, parametros):
    # Si el evento fue el clic izquierdo del mouse
    if event == cv2.EVENT_LBUTTONDOWN:
        # Dibujar un círculo relleno (-1) centrado en el clic:
        # centro (x, y), radio 50, color azul en BGR (255, 0, 0)
        cv2.circle(imagen, (x, y), 50, (255, 0, 0), -1)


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
