import cv2                                    # Importar OpenCV (procesamiento de imágenes)
import numpy as np                            # Importar NumPy (las imágenes son arrays)
imagen = np.zeros((500, 500, 3), dtype=np.uint8)  # Crear imagen negra de 500x500 (alto, ancho, 3 canales)


def dibujar(event, x, y, etiquetas, parametros):                    # Función que OpenCV llama con cada evento del mouse
    if event == cv2.EVENT_LBUTTONDOWN:                              # Si se apretó el botón izquierdo del mouse
        cv2.circle(imagen, (x, y), 50, (255, 0, 0), -1)             # Dibujar círculo azul relleno en el lugar del clic


def main():                                                         # Función principal del programa
    cv2.namedWindow(winname='mi_imagen')                            # Crear la ventana llamada "mi_imagen"
    cv2.setMouseCallback('mi_imagen', dibujar)                      # Conectar esa ventana con la función dibujar()
    while True:                                                     # Bucle infinito para que la ventana no se cierre
        cv2.imshow('mi_imagen', imagen)                             # Mostrar la imagen (ya con los círculos dibujados)
        if cv2.waitKey(10) & 0xFF == 27:                            # Esperar 10 ms una tecla; si es ESC (27) se sale
            break                                                   # Cortar el bucle infinito
    cv2.destroyAllWindows()                                         # Cerrar todas las ventanas de OpenCV


if __name__ == "__main__":                                          # Solo si este archivo se ejecuta directamente
    main()                                                          # Llamar a la función principal
