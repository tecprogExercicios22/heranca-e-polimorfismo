# Classe abstrata Expressao.
# Define o contrato da hierarquia de expressoes numericas:
# calcular(), toString() e clone().

from abc import ABC, abstractmethod


class Expressao(ABC):
    @abstractmethod
    def calcular(self) -> float:
        ...

    @abstractmethod
    def toString(self) -> str:
        ...

    @abstractmethod
    def clone(self) -> "Expressao":
        ...
