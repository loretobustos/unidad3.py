from empleado import Empleado

class Sueldo(Empleado):
    def __init__(self, id, apellidos, nombres, cargo, direccion,sueldoBase,bono,hrsExtras):
        super().__init__(id, apellidos, nombres, cargo, direccion)
        self.sueldoBase=sueldoBase
        self.bono=bono
        self.hrsExtras=hrsExtras
    
    def mostrarSueldo(self):
        totalSueldo=0
        pass
    