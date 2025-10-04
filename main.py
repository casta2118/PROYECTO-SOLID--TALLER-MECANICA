from controllers.repuestos import RepuestosController
from views.repuestos import Repuestoslistview

def main():
    repuestos_controller = RepuestosController()
    repuestos = repuestos_controller.listar_repuestos()
    
    repuestos_view = Repuestoslistview(repuestos)   
    repuestos_view.imprimir_listado()
    

if __name__ == "__main__":
        main()
        
    