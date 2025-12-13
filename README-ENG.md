# Fractions with Abstract Classes in Python

An educational example of Object-Oriented Programming that implements a **Fraction** class capable of performing the four basic operations (+, −, ×, ÷) using an **abstract class** (`Numerica`) with `@abstractmethod`.

### What the code does

* Defines the `Numerica` interface that **forces** any subclass to implement the methods `Add`, `Subtract`, `Multiply`, and `Divide`.
* The `Fraction` class inherits from `Numerica` and implements them correctly:

  * Addition and subtraction with different denominators
  * Direct multiplication
  * Division by multiplying by the reciprocal
* Includes a `show()` method to print the fraction.
* At the end of the file, there is a small test program using the fractions **2/5** and **3/5** that displays the results of each operation.
