# Interface Classificavel (classe abstrata pura no C++).
# Define o contrato maiorQue() que permite ordenar objetos.

from abc import ABC, abstractmethod


class Classificavel(ABC):
    @abstractmethod
    def maiorQue(self, outro: "Classificavel") -> bool:
        ...
