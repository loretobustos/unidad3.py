from estudiante import Estudiante

lista=[]
est=Estudiante(1,"Tomas",20)
lista.append(est)
est=Estudiante(2,"Loreto",25)
lista.append(est)
est=Estudiante(3,"Oscar",19)
lista.append(est)

while True:
    est.menu()
    opcion=int(input("Ingresa una opción (1-6): ")) # Tarea Crear método, validar y excepciones
    match opcion:
        case 1:
            id=est.leerId()
            posicion,item=est.buscarEstudiante(id,lista)
            if item==None:
                lista.append(est.agregarEstudiante(id))
            else:
                print("ID ocupado, pertenece a: ",item.nombre)
        case 2:
            id=est.leerId()
            posicion,item=est.buscarEstudiante(id,lista)
            if item!=None:
                print("Estudiante encontrado:")
                print(item.mostrarEstudiante())
            else:
                print("Estudiante NO encontrado:")
        case 3:
            est.subMenuActualizar()
            opcionSM=input("Selecciona una opción (A,B,C): ")
            # LO DEMAS TAREA !!!!
        case 4:
            id=est.leerId()
            posicion,item=est.buscarEstudiante(id,lista)
            if item!=None:
                del lista[posicion]
                print("Estudiante eliminado/a correctamente ")
            else:
                print("Estudiante NO existe")
        case 5:
            est.subMenu()
            opcionSM=input("Selecciona una opción (A,B,C): ")
            match opcionSM:
                case 'A':
                    print("\nID\tNOMBRE\tEDAD")
                    for item in lista:
                        print(item.mostrarEstudiante())
                case 'B':
                    id=est.leerId()
                    posicion,item=est.buscarEstudiante(id,lista)
                    if item!=None:
                        print("Estudiante encontrado:")
                        print(item.mostrarEstudiante())
                    else:
                        print("Estudiante NO encontrado:")
        case 6:
            print("\nProceso finalizado...")
            break


"""
# Recorriendo la lista usando contador
print("ID\tNOMBRE\tEDAD")
for i in range(len(lista)):
    print(lista[i].mostrarEstudiante())

print()
# Recorriendo la lista usando iterable 
print("ID\tNOMBRE\tEDAD")
for item in lista:
    print(item.mostrarEstudiante())

"""

