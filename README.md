# Mis Scripts de Python

Repositorio de scripts de la materia **Reconocimiento Visual**.
Proyecto base para organizar scripts de Python por carpetas temáticas.

## Estructura

- `main.py`: punto de entrada del proyecto base
- `validators/`: carpeta con validadores reutilizables
  - `string_validators.py`: funciones para validar strings
- `opencv/`: trabajos prácticos de OpenCV
  - `14_opencv_dibujar_en_una_imagen_con_el_mouse.py`: cada clic dibuja un círculo azul relleno sobre una imagen negra de 500×500
  - `15_opencv_dibujar_sobre_una_imagen_con_el_mouse.py`: al arrastrar con el mouse se dibuja un rectángulo azul relleno

## Instalación

```bash
py -m pip install opencv-python
python -m pip install matplotlib
python -c "import cv2; print(cv2.__version__)"
```

O bien, todas las dependencias juntas:

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
python main.py
python opencv/14_opencv_dibujar_en_una_imagen_con_el_mouse.py
python opencv/15_opencv_dibujar_sobre_una_imagen_con_el_mouse.py
```

En los programas de OpenCV se dibuja con el mouse sobre la ventana `mi_imagen`
y se termina presionando la tecla **ESC**.

## Tecnologías

- Python
- OpenCV (`opencv-python`)
- NumPy
- Matplotlib
- Visual Studio Code
- Git / GitHub
