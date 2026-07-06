from Empregado import Empregado
from Faxineiro import Faxineiro
from Gerente import Gerente


def main():
    # Vetor de empregados
    empregados = []
    pEmpregado = None
    qntDeEmpregados = 0

    # Programa
    print("Entre com a quantidade de empregados que deseja cadastrar:", end="")
    qntDeEmpregados = int(input())

    somaSalarios = 0
    cont = 0
    while cont < qntDeEmpregados:
        print("Entre com o indice do funcionario: ")
        print("1. Faxineiro")
        print("2. Gerente")
        op = int(input())

        if op != 1 and op != 2:
            print("Indice invalido!")
        else:
            nome = input("Nome: ")
            CPF = int(input("CPF: "))
            horaTrabalhada = int(input("Horas trabalhadas: "))

            if op == 1:
                pEmpregado = Faxineiro(nome, CPF)
            else:
                bonus = float(input("Bonus: "))
                pEmpregado = Gerente(nome, CPF, bonus)

            if pEmpregado is not None:
                # Insere no vetor e soma o salario ao total
                empregados.append(pEmpregado)
                somaSalarios += pEmpregado.calculaSalario(horaTrabalhada)
                print(f"Salario: R$ {pEmpregado.calculaSalario(horaTrabalhada):g}")
                cont += 1
            else:
                print("Nao foi possivel criar funcionario. Finalizando programa")
                return

    # Impressao dos dados dos funcionarios
    for pEmpregado in empregados:
        pEmpregado.mostraDados()

    # Soma dos salarios
    print(f"Soma dos salarios: R$ {somaSalarios:g}")


if __name__ == "__main__":
    main()
