# Estándar en Python:
# Este archivo indica que la carpeta validators es un paquete de Python.
#
# QUÉ HACE: al existir __init__.py, Python trata a la carpeta
# "validators" como un paquete importable. Gracias a eso, otro
# archivo del proyecto puede hacer:
#
#     from validators.string_validators import empieza_con_vocal
#
# SIN este archivo, Python no reconoce la carpeta como paquete y
# ese import falla con ModuleNotFoundError.
#
# PARA REUTILIZAR EN EL PARCIAL: cada vez que crees una carpeta nueva
# para agrupar módulos (por ejemplo, "opencv/" con funciones que
# también quieras importar desde otro archivo), creá un
# __init__.py vacío o con este comentario adentro. Si los scripts
# solo se ejecutan directamente (como en los Trabajos 14 y 15),
# no hace falta.
