import math
from typing import Callable


class BasicOperations:
    @staticmethod
    def add(a: float, b: float) -> float:
        return a + b

    @staticmethod
    def subtract(a: float, b: float) -> float:
        return a - b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        return a * b

    @staticmethod
    def divide(a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Division by zero.")
        return a / b

    @staticmethod
    def power(a: float, b: float) -> float:
        return math.pow(a, b)

    @staticmethod
    def root(radicand: float, degree: float) -> float:
        if degree == 0:
            raise ZeroDivisionError("Root degree cannot be zero.")
        if radicand < 0 and degree % 2 == 0:
            raise ValueError("Raíz par de número negativo no está definida en reales.")
        return math.copysign(abs(radicand) ** (1 / degree), radicand)


class ComplexOperations:
    @staticmethod
    def add(a: complex, b: complex) -> complex:
        return a + b

    @staticmethod
    def subtract(a: complex, b: complex) -> complex:
        return a - b

    @staticmethod
    def multiply(a: complex, b: complex) -> complex:
        return a * b
