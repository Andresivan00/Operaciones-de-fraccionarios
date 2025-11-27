# Fracciones con Clases Abstractas en Python

Ejemplo educativo de Programación Orientada a Objetos que implementa una clase **Fraccion** capaz de realizar las cuatro operaciones básicas (+, −, ×, ÷) utilizando una **clase abstracta** (`Numerica`) con `@abstractmethod`.

### Qué hace el código
- Define la interfaz `Numerica` que **obliga** a cualquier subclase a implementar los métodos `Sumar`, `Restar`, `Multiplicar` y `Dividir`.
- La clase `Fraccion` hereda de `Numerica` y los implementa correctamente:
  - Suma y resta con denominadores distintos
  - Multiplicación directa
  - División multiplicando por la inversa
- Incluye un método `mostrar()` para imprimir la fracción.
- Al final del archivo hay un pequeño programa de prueba con las fracciones **2/5** y **3/5** que muestra los resultados de cada operación.
