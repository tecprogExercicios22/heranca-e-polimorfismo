# Classe ContaEspecial, derivada de ContaCorrente.
# Sobrescreve sacar() aplicando uma taxa menor (1%).

from ContaCorrente import ContaCorrente


class ContaEspecial(ContaCorrente):
    def __init__(self):
        super().__init__()

    def sacar(self, valor: float) -> None:
        taxa = valor * 0.01  # 1% de taxa sobre o valor sacado

        if valor < 0.0:
            print("Valor de saque invalido")
        elif valor + taxa > self._saldo:
            print("Saldo insuficiente para saque!")
        else:
            self._saldo -= valor + taxa
