from empleado import Empleado

class Sueldo(Empleado):
    def __init__(self, id, apellidos, nombres, cargo, hrsContrato, estado, horario,
                 sueldoBase,bono,incentivo):
        super().__init__(id, apellidos, nombres, cargo, hrsContrato, estado, horario)
        self.sueldoBase=sueldoBase
        self.bono=bono
        self.incentivo=incentivo
    
    def __str__(self) -> str:
        return super().__str__()
    
