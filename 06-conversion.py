resultado = input("Ingresa tu edad:")
print(type(resultado))
numero = int(resultado)  # int pasa la variable a tipo entero
print(numero + 2)
str(22) # str pasa la variable a tipo cadena
float("22.13") # float pasa la variable a tipo flotante
bool("un string") # bool pasa la variable a tipo booleano, la mayoria pasa a true
# bool solo evalua a falso: False, 0, None, "", [], {}, set(), y cualquier objeto que tenga un valor de longitud de 0.
bool(None) # False
