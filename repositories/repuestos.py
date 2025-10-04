from models.repuestos import Repuesto


class Repuestosrepository:
    def __init__(self):
        self.repuestos = [
            Repuesto("filtro de aire",10.0,10),
            Repuesto("Aceite de motor ",25.0,20),
            Repuesto("Bujias",8.8,20)
                        
                        ]
        
    def obtener_repuestos(self):
        return self.repuestos
    
    
    def buscar_repuestos(self, nombre):
        for repuesto in self.repuestos:
            if repuesto == nombre:
                return repuesto