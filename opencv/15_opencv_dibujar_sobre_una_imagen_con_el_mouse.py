# Trabajo 15 - OpenCV: Dibujar sobre una imagen con el mouse
# Al arrastrar con el botón izquierdo apretado se dibuja un rectángulo azul
# relleno desde el punto donde se empezó el arrastre hasta la posición actual.
# Para terminar el programa, apretar la tecla ESC.

# Importar librerías
import cv2
import numpy as np

# Definimos variables globales
dibujando = False
valor_x = 0
valor_y = 0

# Definir una imagen de color negro
imagen = np.zeros((500, 500, 3), dtype=np.uint8)


# Definir la función para dibujar con el mouse
# event: evento que se produce al apretar el mouse
# x,y: coordenadas donde se produjo el evento
def dibujar(event, x, y, etiquetas, parametros):
    global dibujando, valor_x, valor_y

    if event == cv2.EVENT_LBUTTONDOWN:
        dibujando = True  # Porque estamos empezando a dibujar
        valor_x = x
        valor_y = y
    elif event == cv2.EVENT_MOUSEMOVE:
        if dibujando == True:
            cv2.rectangle(imagen, (valor_x, valor_y), (x, y), (255, 0, 0), -1)
    elif event == cv2.EVENT_LBUTTONUP:
        dibujando = False
        cv2.rectangle(imagen, (valor_x, valor_y), (x, y), (255, 0, 0), -1)


# Método Principal
def main():
    # Conectar la imagen de color negro con la función que dibuja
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
