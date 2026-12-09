password=input("Introdusca su contraseña: ")
if len(password)<6 or len(password)>8:
    print("Error, el password té una longitud que no compleix els requisits")
else:
    if not ("1" <= password[0] <= "5"):
        print("Error en el caràcter 1,",end="")
    if not password[1].islower():
        print("Error en el caràcter 2,",end="")
    if not password[2].isupper():
         print("Error en el caràcter 3,",end="")
    if password[3] not in "*_@":
        print("Error en el caràcter 4,",end="")
    if not password[4].islower():
        print("Error en el caràcter 5,",end="")
    if not ("6" <= password[5] <= "9"):
        print("Error en el caràcter 6,",end="")
    if len(password) >= 7 and password[6] not in "&/#":
        print("Error en el caràcter 7,",end="")
    if len(password) == 8 and not ("0" <= password[7] <= "5"):
        print("Error en el caràcter 8,",end="")
    else:
        print("El format del PASSWORD és correcte")