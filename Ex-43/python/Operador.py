# Classe abstrata Operador: no interno da arvore com duas sub-expressoes.
# Os atributos m_esquerda e m_direita sao protegidos (_) para que as
# classes derivadas (Soma, Subtracao, etc.) os acessem.

from abc import abstractmethod

from Expressao import Expressao


class Operador(Expressao):
    def __init__(self, esq: Expressao, dir: Expressao):
        if esq is None or dir is None:
            raise ValueError("Operandos nulos nao sso permitidos")
        self._esquerda = esq
        self._direita = dir

    def toString(self) -> str:
        return ("(" + self._esquerda.toString() + " " +
                self.getOperadorSimbolo() + " " +
                self._direita.toString() + ")")

    @abstractmethod
    def getOperadorSimbolo(self) -> str:
        ...
