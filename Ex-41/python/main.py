from ContaCorrente import ContaCorrente
from ContaEspecial import ContaEspecial


def main():
    contaCorrente = ContaCorrente()
    contaEspecial = ContaEspecial()

    valor = 1000.0
    print(f"Valor depositado em ambas contas: R$ {valor:g}")
    contaCorrente.depositar(valor)
    contaEspecial.depositar(valor)

    valor = 100.0
    print(f"Valor sacado em ambas contas: R$ {valor:g}")
    contaEspecial.sacar(valor)
    contaCorrente.sacar(valor)

    print(f"Saldo conta corrente apos o saque: R$: {contaCorrente.getSaldo():g}")
    print(f"Saldo conta especial apos o saque: R$: {contaEspecial.getSaldo():g}")


if __name__ == "__main__":
    main()
