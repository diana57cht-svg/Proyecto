from PyQt5 import QtWidgets, uic
from clases.ej3 import BuscadorX

class VentanaEjer3(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana3.ui", self)
        
        self.boton_calcular.clicked.connect(self.ejecutar_busqueda)
        self.show()

    def ejecutar_busqueda(self):
        p = float(self.lineEdit_p.text())
        dof = int(self.lineEdit_dof.text())
        
        buscador = BuscadorX(p, dof)
        resultado_x = buscador.encontrar_x() 
        
        self.label_resultado.setText(str(resultado_x))