class Estudiante():
    def __init__(self,id,nombre,edad):
        self.id=id
        self.nombre=nombre
        self.edad=edad
    
    def mostrarEstudiante(self):
        return  str(self.id)+"\t"+\
                self.nombre+"\t"+\
                str(self.edad)
    
    def menu(self):
        print("\nMENU DE OPCIONES")
        print("1. Agregar Estudiante (Create)")
        print("2. Buscar Estudiante (Read)")
        print("3. Actualizar Estudiante (UpDate)")
        print("4. Eliminar Estudiante (Delete)")
        print("5. Buscar Estudiante")
        print("6. Salir")

    def subMenu(self):
        print("\nSUB-MENU BUSCAR")
        print("A. Mostrar todos los Estudiante")
        print("B. Buscar un Estudiante")
        print("C. Volver al Menú Principal")

    def subMenuActualizar(self):
        print("\nSUB-MENU ACTUALIZAR")
        print("A. Actualizar nombre")
        print("B. Actualizar edad")
        print("C. Volver al Menú Principal")
    
    def leerId(self):
        return int(input("Ingresa ID: "))
        # TAREA: Controlar excepciones y validar
    
    def buscarEstudiante(self,id,lista):
        for i in range(len(lista)):
            if id==lista[i].id:
                return i,lista[i]
        return -1,None
        """
        for item in lista:
            if id==item.id:
                return item
        return None
        """
    def agregarEstudiante(self,id):
        nombre=input("Ingresa tu nombre: ")
        edad=int(input("Ingresa tu edad: "))
        return Estudiante(id,nombre,edad)
        # TAREA: Controlar excepciones y validar
        


