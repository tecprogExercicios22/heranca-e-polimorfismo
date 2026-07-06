# Classe ContaCorrente.
# O atributo saldo eh protegido (_) para que ContaEspecial derive de
# ContaCorrente e o acesse.


class ContaCorrente:
    def __init__(self):
        self._saldo = 0.0

    def depositar(self, valor: float) -> None:
        if valor > 0.0:
            self._saldo += valor
        else:
            print("Valor de deposito invalido!")

    def sacar(self, valor: float) -> None:
        taxa = valor * 0.05  # 5% de taxa sobre o valor sacado

        if valor < 0.0:
            print("Valor de saque invalido")
        elif valor + taxa > self._saldo:
            print("Saldo insuficiente para saque!")
        else:
            self._saldo -= valor + taxa

    def getSaldo(self) -> float:
        return self._saldo
