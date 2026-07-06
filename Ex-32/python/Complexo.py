import math


class Complexo:
    # Atributos real e imag sao protegidos (_) para que a classe Real
    # derive de Complexo e os acesse.
    def __init__(self, real: float = 0.0, imag: float = 0.0):
        self._real = real
        self._imag = imag

    def modulo(self) -> float:
        # Retorna o modulo do numero complexo.
        return math.sqrt((self._real * self._real) + (self._imag * self._imag))

    def angulo(self) -> float:
        # Retorna o angulo do numero complexo em graus 0 a 180.
        mod = self.modulo()
        if mod == 0:
            # Replica o comportamento do C++: acos(0/0) = acos(nan) = nan
            return float('nan')
        # Converte de rad para grau
        return math.acos(self._real / mod) * 180.0 / math.pi

    # sets e gets
    def setReal(self, real: float):
        self._real = real

    def setImag(self, imag: float):
        self._imag = imag

    def getReal(self) -> float:
        return self._real

    def getImag(self) -> float:
        return self._imag
