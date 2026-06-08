agenda={}
nombres = []
telefonos = []
for x in range(3):
    while True:
        nombre=input(f"Ingrese su nombre {x+1}: ")
        if len(nombre)>=3:
            print("Nombre válido")
            break
        print("Error el nombre debe ser mayor o igual a 3 letras")
    while True:
        try:
            telefono=int(input(f"Ingrese telefono {x+1}: "))
            if len(telefono)==8:
                print("Número válido")
                nombres.append(nombre)
                telefonos.append(telefono)
            else:
                print("Error! el número debe contener 8 cáracteres")
        except ValueError:
                print("Error, ingrese un número entero positivo")

                agenda["Nombres"] = nombre
                agenda["telefonos"] = telefono
for x in agenda:
    print(x,"-",agenda[x])