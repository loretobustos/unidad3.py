class Persona():
    def __init__(self,id,nombre):
        self.__id=id
        self.nombre=nombre

    def mostrarPersona(self):
        print("\t*** NÓMINA PERSONA ***")
        print("\t-",self.id)
        print("\t-",self.nombre)
    
    # GETTER y SETTER
    def getId(self):
        return self.__id

    def setId(self,id):
        self.__id=id

    