# Trabajo 14 - OpenCV: Dibujar en una imagen con el mouse
# Cada clic izquierdo dibuja un círculo azul relleno (radio 50) en esa posición.
# Para terminar el programa, apretar la tecla ESC.

# Importar librerías
import cv2
import numpy as np

# Definir una imagen de color negro
imagen = np.zeros((500, 500, 3), dtype=np.uint8)


# Definir la función para dibujar con el mouse
# event: evento que se produce al apretar el mouse
# x,y: coordenadas donde se produjo el evento
def dibujar(event, x, y, etiquetas, parametros):
    # Si el evento fue el clic izquierdo del mouse
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.circle(imagen, (x, y), 50, (255, 0, 0), -1)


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
