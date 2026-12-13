def empieza_con_vocal(texto):                                       # Función: devuelve True si el texto empieza con vocal, False si no
    if not isinstance(texto, str):                                  # Si lo que llegó no es un texto (string) se devuelve False
        return False                                                # Devolver False (no se puede evaluar un dato que no es texto)
    texto = texto.strip()                                           # Sacar los espacios del principio y del final ("  hola" -> "hola")
    if texto == "":                                                 # Si después de limpiar quedó vacío, no hay primera letra para mirar
        return False                                                # Devolver False (un texto vacío no empieza con vocal)
    primera_letra = texto[0]                                        # Guardar la primera letra (la posición 0 del texto)
    return primera_letra in "aeiouAEIOU"                            # Devolver True solo si la primera letra es una vocal
