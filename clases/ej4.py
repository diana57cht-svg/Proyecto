import math
from clases.calc import Calcular
from clases.ej2 import FuncionT, Simpson
from clases.ej3 import BuscadorX

class AnalisisCompleto:
    def __init__(self, xk, x_list, y_list):
        self.calc = Calcular(xk, x_list, y_list)
        self.n = len(x_list)
        self.dof = self.n - 2

    def calcular_significancia(self):
        r = self.calc.calcular_r()
        r2 = self.calc.calcular_r2()
        x = (abs(r) * math.sqrt(self.dof)) / math.sqrt(1 - r2)
        
        f = FuncionT(self.dof)
        simpson = Simpson(f, 0, x)
        simpson.calcular()
        p = simpson.resultado
        
        return 1 - (2 * p)

    def calcular_rango_70(self):
        buscador = BuscadorX(0.35, self.dof)
        valor_t = buscador.encontrar_x()
        
        b0 = self.calc.calcular_b0()
        b1 = self.calc.calcular_b1()
        sumatoria_error = 0
        for i in range(self.n):
            sumatoria_error += (self.calc.y[i] - b0 - b1 * self.calc.x[i])**2
        
        sigma = math.sqrt((1 / self.dof) * sumatoria_error)
        
        sum_x = sum(self.calc.x)
        x_avg = sum_x / self.n
        sum_var_x = sum((xi - x_avg)**2 for xi in self.calc.x)
        
        raiz = math.sqrt(1 + (1/self.n) + ((self.calc.xk - x_avg)**2 / sum_var_x))
        
        return valor_t * sigma * raiz