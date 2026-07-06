from abc import ABC, abstractmethod


class Conta(ABC):
    # Atributos saldo e conta sao protegidos (_) para que as classes
    # ContaCorrente e ContaPoupanca derivem de Conta e os acessem.
    def __init__(self, id: int = -1):
        self._conta = id
        self._saldo = 0.0

    def depositar(self, quantia: float):
        if quantia <= 0.0:
            return
        self._saldo += quantia

    def getSaldo(self) -> float:
        return self._saldo

    def sacar(self, quantia: float) -> bool:
        if self._saldo - quantia < 0.0:
            return False
        self._saldo -= quantia
        return True

    # Metodo virtual puro -> abstrato
    @abstractmethod
    def aplicarJurosDiarios(self, dias: int):
        ...

    def getNumeroConta(self) -> int:
        return self._conta
