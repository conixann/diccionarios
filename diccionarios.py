#Diccionario, no tiene posiciones 
#La llave identifica el valor
#Diccionario = {"Llave(KEY):Valor(VALUE)"}
#EJEMPLO: persona = {"rut":16.666}
persona= {
    "rut":215478114,
    "nombre": "Elsa",
    "apellido": "Pato",
    "edad": 67,
    "altura": 1.65,
    "usa_lentes": True
}
print(persona["rut"])

#Vamos a ver como recorrer un diccionario:
for x in persona:
    print(x)

for x in persona:
    print(persona [x])

for x in persona:
    print(x, "-", persona[x])

#El valor de "x" equivale a la cantidad de llaves dentro de el diccionario
print(persona.keys()) #me entrega una lista con las llaves de el diccionario
print(persona.values()) #me entrega una lista con los valores de el diccionario
print(persona.items()) #me pasa una tupla

#Las tuplas su tamaño es fijo es una lista (fija)
#Como se modifica un diccionario:
persona["mascota"] = "Cholito" #la variable no existia hasta ahora y si la llave no existe, la agrega
persona["edad"] = 26 #Si la llave existe y tenia un valor guardado, modifica el valor
persona.pop("altura") #al indicar la llave se elimina la llave y el valor
persona.get("altura") #obtiene el valor de una llave, si no existe, entrega un none es decir q no da error
print(len(persona)) #imprime cuantas parejas de llave-valor existen