from PyQt5 import QtWidgets, uic
from clases.ej4 import AnalisisCompleto

class VentanaEjer4(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana4.ui", self)
        self.caso = 1
        
        self.boton_caso1.clicked.connect(self.seleccionar_caso1)
        self.boton_caso2.clicked.connect(self.seleccionar_caso2)
        self.boton_caso3.clicked.connect(self.seleccionar_caso3)
        self.boton_caso4.clicked.connect(self.seleccionar_caso4)
        self.boton_calcular.clicked.connect(self.ejecutar)
        self.show()

    def seleccionar_caso1(self): self.caso = 1
    def seleccionar_caso2(self): self.caso = 2
    def seleccionar_caso3(self): self.caso = 3
    def seleccionar_caso4(self): self.caso = 4

    def ejecutar(self):
        xk = float(self.lineEdit_xk.text())
        
        x_datos = [130, 650, 99, 150, 128, 302, 95, 945, 368, 961]
        
        if self.caso == 1:
            y_datos = [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601]
        elif self.caso == 2:
            y_datos = [15.0, 69.9, 6.5, 22.4, 28.4, 65.9, 19.4, 198.7, 38.8, 138.2]
        elif self.caso == 3:
            x_datos = [163, 765, 141, 166, 137, 355, 136, 1206, 433, 1130]
            y_datos = [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601]
        else: # Caso 4
            x_datos = [163, 765, 141, 166, 137, 355, 136, 1206, 433, 1130]
            y_datos = [15.0, 69.9, 6.5, 22.4, 28.4, 65.9, 19.4, 198.7, 38.8, 138.2]

        analisis = AnalisisCompleto(xk, x_datos, y_datos)
        
        yk = analisis.calc.predecir_yk()
        sig = analisis.calcular_significancia()
        rango = analisis.calcular_rango_70()
        
        self.label_yk.setText(str(yk))
        self.label_sig.setText(str(sig))
        self.label_upi.setText(str(yk + rango))
        self.label_lpi.setText(str(yk - rango))