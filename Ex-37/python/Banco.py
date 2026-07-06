import os

from Conta import Conta
from ContaCorrente import ContaCorrente
from ContaPoupanca import ContaPoupanca

CLEAR = "clear"  # Mudar para "cls" no windows


class Banco:
    # Atributo static do C++ -> atributo de classe
    idConta = 0

    def __init__(self):
        # vector<Conta*> contas
        self.__contas = []
        self.exec()

    def exec(self):
        opcao = 1
        while opcao != 0:
            opcao = self.MenuPrincipal()
            if opcao == 1:
                self.criarNovaConta()
            elif opcao == 2:
                self.lerSaldo()
            elif opcao == 3:
                self.depositarEmConta()
            elif opcao == 4:
                self.sacar()
            elif opcao == 5:
                self.aplicarJuros()
            else:
                pass

    # Imprime menu Principal e retorna a opcao escolhida
    def MenuPrincipal(self) -> int:
        opcao = -1

        while opcao < 0 or opcao > 5:
            os.system(CLEAR)
            print("===================== MENU =====================")
            print("1 - Criar nova conta\n2 - Ler saldo de conta\n3 - Depositar\n4 - Sacar\n5 - Aplicar juros diários\n0 - Sair")
            print("Selecione uma opcao: ", end="")
            opcao = self.__lerInt()

        return opcao

    # Funcao para criar uma nova conta no banco
    def criarNovaConta(self):
        opcao = 0

        while opcao != 1 and opcao != 2:
            os.system(CLEAR)
            print("================== NOVA CONTA ==================")
            print("1 - Criar nova conta corrente\n2 - Criar nova conta poupança")
            print("Selecione uma opcao: ", end="")
            opcao = self.__lerInt()

        if opcao == 1:
            novaConta = ContaCorrente(Banco.idConta)
            Banco.idConta += 1
            self.__contas.append(novaConta)
            print("Nova conta criada com id %04d" % novaConta.getNumeroConta())
        else:
            novaConta = ContaPoupanca(Banco.idConta)
            Banco.idConta += 1
            self.__contas.append(novaConta)
            print("Nova conta criada com id %04d" % novaConta.getNumeroConta())

        self.__getchar()

    # Ler saldo em tal conta
    def lerSaldo(self):
        pAux = self.encontraConta()

        if pAux:
            print("Saldo da conta: %.2f" % pAux.getSaldo())

        self.__getchar()

    # Deposita uma quantia em cada conta
    def depositarEmConta(self):
        pAux = self.encontraConta()

        if pAux:
            print("Digite a quantidade a depositar: ", end="")
            quantia = self.__lerFloat()
            if quantia <= 0.0:
                print("Quantia invalida, operaçao nao sucedida!")
            else:
                pAux.depositar(quantia)
                print("Sucesso!")

        self.__getchar()

    # Saca dinheiro de certa conta
    def sacar(self):
        pAux = self.encontraConta()

        if pAux:
            print("Digite a quantidade a sacar: ", end="")
            quantia = self.__lerFloat()
            # sacar retorna True se foi possivel fazer o saque, ou False do contrario
            if pAux.sacar(quantia):
                print("Sucesso!")
            else:
                print("Saldo insuficiente, operaçao nao realizada!")

        self.__getchar()

    # Aplica juros em todas as contas
    def aplicarJuros(self):
        dias = -1

        while dias <= 0:
            os.system(CLEAR)
            print("Informe o numero de dias para aplicar os juros: ", end="")
            dias = self.__lerInt()

        for pAux in self.__contas:
            if pAux:
                pAux.aplicarJurosDiarios(dias)

    # Retorna uma referencia para uma conta com um certo id, ou None se nao encontrar
    def encontraConta(self):
        id = -1

        while id < 0:
            os.system(CLEAR)
            print("Informe o numero da conta: ", end="")
            id = self.__lerInt()

        for pAux in self.__contas:
            if pAux is not None:
                if pAux.getNumeroConta() == id:
                    return pAux

        print("Conta nao encontrada!")

        return None

    # Auxiliares para leitura de stdin (replicam scanf), com tratamento de EOF
    @staticmethod
    def __lerInt() -> int:
        try:
            return int(input())
        except (EOFError, ValueError):
            return 0

    @staticmethod
    def __lerFloat() -> float:
        try:
            return float(input())
        except (EOFError, ValueError):
            return 0.0

    @staticmethod
    def __getchar():
        # Equivalente ao getchar() que consome o "Enter" / pausa.
        try:
            input()
        except EOFError:
            pass
