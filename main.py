from validators.string_validators import empieza_con_vocal          # Importar la función empieza_con_vocal desde validators/string_validators.py


def main():                                                         # Función principal del programa
    texto = "Hola Mundo!"                                           # Texto de prueba a analizar (empieza con H)
    if empieza_con_vocal(texto):                                    # Si el texto empieza con vocal...
        print(f'El string "{texto}" empieza con vocal.')            # Mostrar que empieza con vocal
    else:                                                           # Si no empieza con vocal...
        print(f'El string "{texto}" NO empieza con vocal')          # Mostrar que no empieza con vocal


if __name__ == "__main__":                                          # Solo si este archivo se ejecuta directamente (no si se importa)
    main()                                                          # Llamar a la función principal
