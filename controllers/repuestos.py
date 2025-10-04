from repositories.repuestos import Repuestosrepository  

class RepuestosController:
    def __init__(self):
        self.repuestos_repository = Repuestosrepository()
        
    def listar_repuestos(self):
        return self.repuestos_repository.obtener_repuestos()
    
    def buscar_repuesto_por_nombre(self,nombre):
        repuesto = self.repuestos_repository.buscar_repuestos(nombre)
        if not repuesto:
            return "la ultima personsa que vino se lo llevo todo"
        return repuesto
               
        