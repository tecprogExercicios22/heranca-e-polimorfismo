# Fabrica estatica para construir nos da arvore de expressoes.

from Expressao import Expressao
from Operando import Operando
from Soma import Soma
from Subtracao import Subtracao
from Multiplicacao import Multiplicacao
from Divisao import Divisao
from Potencia import Potencia


class ConstrutorExpressao:
    @staticmethod
    def operando(valor: float) -> Expressao:
        return Operando(valor)

    @staticmethod
    def soma(esq: Expressao, dir: Expressao) -> Expressao:
        return Soma(esq, dir)

    @staticmethod
    def subtracao(esq: Expressao, dir: Expressao) -> Expressao:
        return Subtracao(esq, dir)

    @staticmethod
    def multiplicacao(esq: Expressao, dir: Expressao) -> Expressao:
        return Multiplicacao(esq, dir)

    @staticmethod
    def divisao(esq: Expressao, dir: Expressao) -> Expressao:
        return Divisao(esq, dir)

    @staticmethod
    def potencia(base: Expressao, expoente: Expressao) -> Expressao:
        return Potencia(base, expoente)


def limparExpressao(expr) -> None:
    # Em Python o gerenciamento de memoria eh automatico (sem delete).
    pass
