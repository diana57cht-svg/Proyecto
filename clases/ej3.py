from clases.ej2 import FuncionT, Simpson

class BuscadorX:
    def __init__(self, p_objetivo, dof):
        self.p_objetivo = p_objetivo
        self.dof = dof
        self.error_maximo = 0.00001 
        
    def encontrar_x(self):
        x = 1.0  
        d = 0.5  
        direccion_anterior = 0 
        
        while True:
            f = FuncionT(self.dof)
            simpson = Simpson(f, 0, x)
            simpson.calcular()
            p_actual = simpson.resultado
            
            error = self.p_objetivo - p_actual
            
            if abs(error) < self.error_maximo:
                return x
        
            direccion_actual = 1 if error > 0 else -1
            
            if direccion_anterior != 0 and direccion_actual != direccion_anterior:
                d = d / 2
            
            x += d * direccion_actual
            
            direccion_anterior = direccion_actual
            
            if x < 0: x = 0