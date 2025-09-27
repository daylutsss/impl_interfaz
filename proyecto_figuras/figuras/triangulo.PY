from interfaces.figura import Figura

class Triangulo(Figura):
    def __init__(self, lado1: float, lado2: float, lado3: float):
        if min(lado1, lado2, lado3) <= 0:
            raise ValueError("Todos los lados deben ser positivos.")
        if (lado1 + lado2 <= lado3) or (lado1 + lado3 <= lado2) or (lado2 + lado3 <= lado1):
            raise ValueError("Los lados no forman un triángulo válido.")
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3

    def calcular_perimetro(self) -> float:
        return self.lado1 + self.lado2 + self.lado3

    def calcular_area(self) -> float:
        # Fórmula de Herón
        s = self.calcular_perimetro() / 2
        return (s * (s - self.lado1) * (s - self.lado2) * (s - self.lado3)) ** 0.5

    def obtener_nombre(self) -> str:
        return "Triángulo"
