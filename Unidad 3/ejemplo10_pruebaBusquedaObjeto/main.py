class Persona():
    def __init__(self,id,nombre):
        self.id=id
        self.nombre=nombre

# MAIN
def buscarIndice(id,lista):
    for i in range(len(lista)):
        if id==lista[i].id:
            return i
    return -1

lista=[]
lista.append(Persona(1,"Adrian"))
lista.append(Persona(2,"Benjamin"))
lista.append(Persona(3,"Sasha"))

id=int(input("Ingresa ID a buscar: "))

indice=buscarIndice(id,lista)

if indice >=0:
    print("SI, encontrado...")
    print("Está en la posición:",indice)
else:
    print("NO encontrado...")



"""
for item in lista:
    print(item.id,"\t",item.nombre)

objeto=Persona(3,"Sasha")
if objeto in lista:
    print("SI")
else:
    print("NO")
"""
