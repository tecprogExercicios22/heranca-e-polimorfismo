# Classe Operando: folha da arvore de expressoes (um valor numerico).
# O atributo m_valor eh privado (__).

from Expressao import Expressao


class Operando(Expressao):
    def __init__(self, v: float):
        self.__valor = v

    def calcular(self) -> float:
        return self.__valor

    def toString(self) -> str:
        # Equivalente ao std::to_string(double) do C++: 6 casas decimais.
        return f"{self.__valor:.6f}"

    def clone(self) -> Expressao:
        return Operando(self.__valor)

    def getValor(self) -> float:
        return self.__valor

    def setValor(self, v: float) -> None:
        self.__valor = v
