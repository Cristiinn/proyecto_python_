print 
while True:
    print (" MENU ")
    print (" 1. Ingreso de datos ")
    print (" 2. Imprimir datos ")
    print (" 3. Salir ")

    opción = input (" Ingrese su opción: ")

    if opción == "1" : 
        nombre = input ("Ingresa tu nombre: ")
        flag_edad = True
        while flag_edad == True : 
            try:
                edad = int ( input ("Ingresa tu edad: ") )
                flag_edad = False
            except:
                print ("Invalido, debe ingresar un valor númerico")
        email = input ("Ingresa tu email: ")
        print ("Datos ingresados")
    elif opción == "2" :
        print ("Ingreso la opción 2")
    elif opción == "3" :
        print ("Saliendo...")
        break
    else :
        print ("Opción no valida")