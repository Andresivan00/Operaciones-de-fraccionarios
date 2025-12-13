# Import what's needed to create abstract classes
from abc import ABC, abstractmethod 

'''
 -------------------------------------------
 Abstract Class: Numeric
 Serves as template: forces subclasses
 to implement the Add, Subtract, etc. methods
 -------------------------------------------
'''
class Numeric(ABC):
    
    @abstractmethod
    def Add(self, fraction):
        pass
    
    @abstractmethod
    def Subtract(self, fraction):
        pass
    
    @abstractmethod
    def Multiply(self, fraction):
        pass
    
    @abstractmethod
    def Divide(self, fraction):
        pass

'''
 -------------------------------------------
 Class: Fraction
 Implements operations with fractions
 Inherits from abstract class Numeric
 -------------------------------------------
'''
class Fraction(Numeric):
    def __init__(self, num, den):
        # Initialize numerator (_num) and denominator (_den)
        self._num = num
        self._den = den
    '''
     -------------------------
     Method: Add
     If denominators are equal → direct addition
     If not → applies fraction addition rule
     -------------------------
    '''
    def Add(self, fraction):
        if self._den == fraction._den:
            return Fraction(self._num + fraction._num, self._den)
        else:
            return Fraction(((self._num * fraction._den) + (self._den * fraction._num)), 
                             self._den * fraction._den)           
        
    # Method to display the fraction as text
    def display(self):
        return self._num, "/", self._den
    '''
     -------------------------
     Method: Subtract
     Same as addition, but with subtraction
     -------------------------
    '''
    def Subtract(self, fraction):
        if self._den == fraction._den:
            return Fraction(self._num - fraction._num, self._den)
        else:
            return Fraction(((self._num * fraction._den) - (self._den * fraction._num)), 
                             self._den * fraction._den)
        
    def display(self):
        return self._num, "/", self._den
    '''
     -------------------------
     Method: Multiply
     Multiplies numerator by numerator 
     and denominator by denominator
     -------------------------
    '''
    def Multiply(self, fraction):
        return Fraction(self._num * fraction._num, self._den * fraction._den)

    def display(self):
        return self._num, "/", self._den
    '''
     -------------------------
     Method: Divide
     Multiplies the first fraction by
     the inverse of the second
     -------------------------
    '''
    def Divide(self, fraction):
        return Fraction(fraction._num * self._num, fraction._den * self._den)

    def display(self):
        return self._num, "/", self._den

'''
 -------------------------------------------
 Main program: tests
 Creates 2 fractions and applies operations
 -------------------------------------------
'''
p1 = Fraction(2, 5)   # Fraction 2/5
p2 = Fraction(3, 5)   # Fraction 3/5

# Test each operation
print(p1.Add(p2).display())        # (2/5) + (3/5) = 5/5
print(p1.Subtract(p2).display())   # (2/5) - (3/5) = -1/5
print(p1.Multiply(p2).display())   # (2/5) * (3/5) = 6/25
print(p1.Divide(p2).display())     # (2/5) ÷ (3/5) = 10/15
