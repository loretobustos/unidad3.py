from sumar2 import Sumar2
class Sumar3(Sumar2):
    def __init__(self, num1, num2, num3):
        super().__init__(num1, num2)
        self.num3=num3

    def sumar3(self):
        return self.num3 + self.sumar2()


