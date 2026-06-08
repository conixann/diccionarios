diccionario={}

while True:
    nombre=input("Ingrese su nombre:")
    if len(nombre) >= 3:
        print("Nombre válido")
        break
    print("Error el nombre debe contener igual o más de 3 caracteres")

while True:
    try:
        telefono=int(input("Ingrese su numero de telefono (+569):"))
        if len(telefono)==8:
            break
        print("El número de telefono debe contener 8 números.")    
    except ValueError:
        print("Ingrese solo números positivos")

diccionario={
    "nombresillo":nombre,
    "telefonillo":telefono,
}