#Tenia dudas de como concatenar los errores y la AI me dio la solución de ,end=""#
#Estas son las instruucciones para hacer el código#
print("INSTRUCCIONES")
print("1. La longitud del password tiene que tener entre 6 y 7 carácteres")
print("2. Forzar los valores siguientes según la posición indicada")
print("Número mayor o igual a 1 y menor o igual a 5")
print("Una letra minúscula")
print("Una letra mayúscula")
print("Uno de los siguientes símbolos *,_,@")
print("Una letra minúscula")
print("Un número mayor o igual a 6 y menor o igual a 9")
print("Uno de los siguientes símbolos &,/,#")
print("Un número menor o igual a 5")
password=input("Introdusca su contraseña: ")
#En esta linea veo si la contraseña tiene la longitud correcta#
if len(password)<6 or len(password)>8:
    print("Error, el password té una longitud de", len(password) ,"caràcters i  no compleix els requisits.")
else:
    #En esta linea veo si la posición 1 tiene un número entre 1 y 5 con los dos incluidos#
    if not ("1" <= password[0] <= "5"):
        print("Error en el caràcter 1,",end="")
    #En esta linea veo si la posición 2 tiene una letra minúscula#
    if not password[1].islower():
        print("Error en el caràcter 2,",end="")
    #En esta linea veo si la posición 3 tiene una letra mayúscaula#
    if not password[2].isupper():
         print("Error en el caràcter 3,",end="")
    #En esta linea veo si la posición 4 tiene los caracteres indicados#
    if password[3] not in "*_@":
        print("Error en el caràcter 4,",end="")
    #En esta linea veo si la posición 5 tiene una letra minúscula#   
    if not password[4].islower():
        print("Error en el caràcter 5,",end="")
    #En esta linea veo si la posición 6 tiene un número entre 6 y 9 con los dos incluidos#  
    if not ("6" <= password[5] <= "9"):
        print("Error en el caràcter 6,",end="")
    #En esta linea veo si la posición 7 tiene los caracteres indicados#
    if len(password) >= 7 and password[6] not in "&/#":
        print("Error en el caràcter 7,",end="")
    #En esta linea veo si la posición 8 tiene un número menor o igual a 5#
    if len(password) == 8 and not ("0" <= password[7] <= "5"):
        print("Error en el caràcter 8.",end="")
        #Si todo está bien que lo mustre#
    else:
        print("El format del PASSWORD és correcte")