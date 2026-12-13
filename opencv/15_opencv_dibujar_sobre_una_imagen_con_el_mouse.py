import cv2                                    # Importar OpenCV (procesamiento de imágenes)
import numpy as np                            # Importar NumPy (las imágenes son arrays)
dibujando = False                             # Variable global: True mientras se arrastra con el botón apretado
valor_x = 0                                   # Variable global: guarda la x donde empezó el arrastre
valor_y = 0                                   # Variable global: guarda la y donde empezó el arrastre
imagen = np.zeros((500, 500, 3), dtype=np.uint8)  # Crear imagen negra de 500x500 (alto, ancho, 3 canales)


def dibujar(event, x, y, etiquetas, parametros):                    # Función que OpenCV llama con cada evento del mouse
    global dibujando, valor_x, valor_y                              # Usar las variables globales (recordar el arrastre entre eventos)
    if event == cv2.EVENT_LBUTTONDOWN:                              # Si se apretó el botón izquierdo: empieza el arrastre
        dibujando = True                                            # Marcar que estamos dibujando
        valor_x = x                                                 # Guardar la x inicial del rectángulo
        valor_y = y                                                 # Guardar la y inicial del rectángulo
    elif event == cv2.EVENT_MOUSEMOVE:                              # Si el mouse se mueve
        if dibujando == True:                                       # Solo dibujar si el botón sigue apretado
            cv2.rectangle(imagen, (valor_x, valor_y), (x, y), (255, 0, 0), -1)  # Dibujar rectángulo azul relleno hasta la posición actual
    elif event == cv2.EVENT_LBUTTONUP:                              # Si se soltó el botón izquierdo: termina el arrastre
        dibujando = False                                           # Marcar que ya no estamos dibujando
        cv2.rectangle(imagen, (valor_x, valor_y), (x, y), (255, 0, 0), -1)  # Dibujar el rectángulo final


def main():                                                         # Función principal del programa
    cv2.namedWindow(winname='mi_imagen')                            # Crear la ventana llamada "mi_imagen"
    cv2.setMouseCallback('mi_imagen', dibujar)                      # Conectar esa ventana con la función dibujar()
    while True:                                                     # Bucle infinito para que la ventana no se cierre
        cv2.imshow('mi_imagen', imagen)                             # Mostrar la imagen (ya con los rectángulos dibujados)
        if cv2.waitKey(10) & 0xFF == 27:                            # Esperar 10 ms una tecla; si es ESC (27) se sale
            break                                                   # Cortar el bucle infinito
    cv2.destroyAllWindows()                                         # Cerrar todas las ventanas de OpenCV


if __name__ == "__main__":                                          # Solo si este archivo se ejecuta directamente
    main()                                                          # Llamar a la función principal
