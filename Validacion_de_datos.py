import logging

# Configurar logging para registrar mensajes de depuración e información
logging.basicConfig(level=logging.DEBUG)

def validar_datos(nombre, edad, correo):
    try:
        # Verificar que nombre sea una cadena de texto no vacía
        if not isinstance(nombre, str) or not nombre.strip():
            # Si el nombre no es una cadena no vacía, lanzar un ValueError
            raise ValueError("El nombre debe ser una cadena de texto no vacía.")
        
        # Verificar que edad sea un número entero mayor que cero
        if not isinstance(edad, int) or edad <= 0:
            # Si la edad no es un número entero mayor a 0, lanzar un ValueError
            raise ValueError("La edad debe ser un número entero mayor que cero.")
        
        # Verificar que correo contenga '@'
        if '@' not in correo:
            # Si el correo no contiene '@', lanzar un ValueError
            raise ValueError("El correo debe contener un símbolo '@'.")
        
        # Si todas las validaciones pasan, registrar un mensaje de éxito
        logging.info(f"Datos validados correctamente: Nombre: {nombre}, Edad: {edad}, Correo: {correo}")
        return True

    except ValueError as ve:
        # Registrar un error si ocurre un ValueError (por ejemplo, datos inválidos)
        logging.error(f"Error de valor: {ve}")
        return False
    except TypeError as te:
        # Registrar un error si ocurre un TypeError (por ejemplo, tipo incorrecto de dato)
        logging.error(f"Error de tipo: {te}")
        return False
    except Exception as e:
        # Registrar un error si ocurre cualquier otra excepción no anticipada
        logging.error(f"Error inesperado: {e}")
        return False
    finally:
        # Mensaje final que se ejecuta siempre, ocurra o no una excepción
        print("Proceso de validación finalizado.")

def probar_validaciones():
    # Casos de prueba válidos con Liliana y Mariana
    datos_validos = [
        ("Liliana", 25, "liliana@correo.com"),  # Ejemplo con nombre válido
        ("Mariana", 30, "mariana@correo.com")   # Otro ejemplo con nombre válido
    ]
    
    # Casos de prueba inválidos con Jesus y Yoan
    datos_invalidos = [
        ("Jesus", 25, "jesus@correo.com"),  # Correo válido, pero nombre es Jesús (usado como ejemplo de fallo)
        ("Yoan", 22, "yoancorreo.com")      # Correo sin '@' (debería fallar)
    ]
    
    # Ejecutar las pruebas con datos válidos e inválidos
    for datos in datos_validos + datos_invalidos:
        nombre, edad, correo = datos
        print(f"Probando con: {nombre}, {edad}, {correo}")
        resultado = validar_datos(nombre, edad, correo)  # Llamar a la función de validación
        print(f"Resultado: {'Éxito' if resultado else 'Fallido'}\n")  # Imprimir si la validación fue exitosa

# Ejecutar las pruebas solo si este archivo es ejecutado como principal
if __name__ == "__main__":
    probar_validaciones()  # Llamar a la función para probar la validación de datos
