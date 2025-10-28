def crear():        # CREATE
    return input("Ingresa un nombre: ")

def leer():         # READ
    print("Nombres almacenados:")
    for item in lista:
        print("\t-",item)

def actualizar():   # UPDATE
    pass

def eliminar():     # DELETE
    #lista.pop(0)
    # del lista[0]
    dato=buscarPosicionNombre()
    if dato==-1:
        print("Nombre no está en la lista")
    else:
        del lista[dato] # Falta confirmar eliminación
    
def buscarPosicionNombre():
    nombre=input("Nombre a buscar: ").upper()
    for i in range(len(lista)):
        if nombre==lista[i].upper():
            return i    # i es la posición del "nombre" en la lista
    return -1

def menu():  
    print("\nMENÚ DE OPCIONES")
    print("1. Agregar")         # CREATE
    print("2. Leer (*)")        # READ (*) > ¿Qué leo? > Toda la lista? > Un elemento?
    print("3. Actualizar")      # UPDATE
    print("4. Eliminar")        # DELETE
    print("5. Finalizar")

# PP
lista=[]
lista.append("Benjamin")
lista.append("Loreto")
lista.append("Marco")
while True:
    menu()
    opcion=int(input("Cuál es tu opción (1-5): "))
    match opcion:
        case 1:
            lista.append(crear())
        case 2:
            leer()
        case 3:
            actualizar()
        case 4:
            eliminar()
        case 5:
            print("\nProceso finalizado")
            break
