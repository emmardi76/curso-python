texto = "Hola Mundo"
print(texto.upper())  # Convierte el texto a mayúsculas, con el methodo upper
print(texto.lower())  # Convierte el texto a minúsculas, con el methodo lower
print(texto.find("M"))  # Busca la posición de la subcadena "M" en el texto, empieza a contar desde 0
print(texto.find("Mun"))  # Busca la posición de la subcadena "Mun" en el texto, empieza a contar desde 0
# es case sensitive, por lo que si buscamos "m" no lo encontrará
print(texto.replace("Mundo", "Python"))  # Reemplaza la subcadena "Mundo" por "Python" en el texto pero no en la variable original
nuevoTexto = texto.replace("Mundo", "Python")  # Reemplaza la subcadena "Mundo" por "Python" en el texto y lo guarda en una nueva variable
print(texto, nuevoTexto)  # Imprime el texto original y el nuevo texto con el reemplazo
print("Mundo" in texto)  # Verifica si la subcadena "Mundo" está presente en el texto, devuelve True o False