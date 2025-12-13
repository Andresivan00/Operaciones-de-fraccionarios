# Importamos lo necesario para crear clases abstractas
from abc import ABC, abstractmethod 

'''
 -------------------------------------------
 Clase Abstracta: Numerica
 Sirve como plantilla: obliga a las subclases
 a implementar los métodos Sumar, Restar, etc.
 -------------------------------------------
'''
class Numerica(ABC):
    
    @abstractmethod
    def Sumar(self, fraccion):
        pass
    
    @abstractmethod
    def Restar(self, fraccion):
        pass
    
    @abstractmethod
    def Multiplicar(self, fraccion):
        pass
    
    @abstractmethod
    def Dividir(self, fraccion):
        pass

'''
 -------------------------------------------
 Clase: Fraccion
 Implementa operaciones con fracciones
 Hereda de la clase abstracta Numerica
 -------------------------------------------
'''
class Fraccion(Numerica):
    def __init__(self, num, den):
        # Inicializa numerador (_num) y denominador (_den)
        self._num = num
        self._den = den
    '''
     -------------------------
     Método: Sumar
     Si los denominadores son iguales → suma directa
     Si no → aplica regla de suma de fracciones
     -------------------------
    '''
    def Sumar(self, fraccion):
        if self._den == fraccion._den:
            return Fraccion(self._num + fraccion._num, self._den)
        else:
            return Fraccion(((self._num * fraccion._den) + (self._den * fraccion._num)), 
                             self._den * fraccion._den)           
        
    # Método para mostrar la fracción como texto
    def mostrar(self):
        return self._num, "/", self._den
    '''
     -------------------------
     Método: Restar
     Igual que la suma, pero con resta
     -------------------------
    '''
    def Restar(self, fraccion):
        if self._den == fraccion._den:
            return Fraccion(self._num - fraccion._num, self._den)
        else:
            return Fraccion(((self._num * fraccion._den) - (self._den * fraccion._num)), 
                             self._den * fraccion._den)
        
    def mostrar(self):
        return self._num, "/", self._den
    '''
     -------------------------
     Método: Multiplicar
     Multiplica numerador por numerador 
     y denominador por denominador
     -------------------------
    '''
    def Multiplicar(self, fraccion):
        return Fraccion(self._num * fraccion._num, self._den * fraccion._den)

    def mostrar(self):
        return self._num, "/", self._den
    '''
     -------------------------
     Método: Dividir
     Multiplica la primera fracción por
     la inversa de la segunda
     -------------------------
    '''
    def Dividir(self, fraccion):
        return Fraccion(fraccion._num * self._num, fraccion._den * self._den)

    def mostrar(self):
        return self._num, "/", self._den

'''
 -------------------------------------------
 Programa principal: pruebas
 Se crean 2 fracciones y se aplican operaciones
 -------------------------------------------
'''
p1 = Fraccion(2, 5)   # Fracción 2/5
p2 = Fraccion(3, 5)   # Fracción 3/5

# Probamos cada operación
print(p1.Sumar(p2).mostrar())        # (2/5) + (3/5) = 5/5
print(p1.Restar(p2).mostrar())       # (2/5) - (3/5) = -1/5
print(p1.Multiplicar(p2).mostrar())  # (2/5) * (3/5) = 6/25
print(p1.Dividir(p2).mostrar())      # (2/5) ÷ (3/5) = 10/15
