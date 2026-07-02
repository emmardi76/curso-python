edad = 22

print(edad > 18 and edad < 30)  # True, porque ambas condiciones son verdaderas, se ejecuta de izquierda a derecha y se detiene en la primera false
print(edad > 18 or edad < 30)  # True, porque al menos una de las condiciones es verdadera, se ejecuta de izquierda a derecha y se detiene en la primera true
print (not True) # False, porque el operador not invierte el valor booleano de True a False
print(not  (edad > 17))  # False, porque la condición edad > 17 es verdadera, y el operador not invierte el valor booleano a False
