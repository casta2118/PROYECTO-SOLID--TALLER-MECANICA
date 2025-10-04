from models.repuestos import Repuesto



class Repuestoslistview:
    def __init__(self,repuestos):
        self.repuestos = repuestos
        
        
        
    def imprimir_listado(self):
        print("Listado de Repuestos:")
        for repuesto in self.repuestos:
            print(f"Nombre: {repuesto.nombre}, Precio: {repuesto.precio}, Stock: {repuesto.stock}")
            