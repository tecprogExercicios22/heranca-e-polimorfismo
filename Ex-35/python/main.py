from Empregado import Empregado
from Faxineiro import Faxineiro
from Gerente import Gerente


def main():
    ptrEmpregado = None

    print("Entre com o indice do funcionario: ")
    print("1. Faxineiro")
    print("2. Empregado")
    print("3. Gerente")
    op = int(input())

    if op < 1 or op > 3:
        print("Indice invalido. Finalizando programa!")
    else:
        nome = input("Nome: ")
        CPF = int(input("CPF: "))
        horaTrabalhada = int(input("Horas trabalhadas: "))

        if op == 1:
            ptrEmpregado = Faxineiro(nome, CPF)
        elif op == 2:
            cargo = input("Cargo: ")
            ptrEmpregado = Empregado(nome, CPF, cargo)
        else:
            bonus = float(input("Bonus: "))
            ptrEmpregado = Gerente(nome, CPF, bonus)

        if ptrEmpregado is not None:
            ptrEmpregado.mostraDados()
            print(f"Salario: R$ {ptrEmpregado.calculaSalario(horaTrabalhada):g}")
        else:
            print("Nao foi possivel criar o funcionario!")


if __name__ == "__main__":
    main()
