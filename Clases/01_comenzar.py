# Python es un lenguaje interpretado, CaseSensitive y debilmente tipado
# Descargar e Instalar Python: https://www.python.org/
# Para saber si Python esta instalado teclea desde el cmd de windows: C:\Users\Your Name>python --version 
# Para ejecutar un archivo Python, en la línea de comando: C:\Users\Your Name>python nombreArchivo.py
# Desde VSC es CTRL+F5 esto abre la terminal en VSC y ejecuta el archivo
# Instala extensiones de python para VSC en el marketplace

'''
Esto es un comentario
de varias líneas
de código
'''

""" También puedes 
usar comillas dobles """

import sys              #Importar un módulo, en este caso sys
print(sys.version)      # Consultar la versión de python desde el editor

# Entrada y salida de datos
print("Hola Mundo!")          # Imprime una salida
nombre=input("Dime tu nombre: ")     # Te pide una entrada, dará un tipo texto
print("Que tal estás " + nombre + " ?")
# Python usa sangría para indicar un bloque de código, en lugar de { }
input("Pulsa enter para salir")