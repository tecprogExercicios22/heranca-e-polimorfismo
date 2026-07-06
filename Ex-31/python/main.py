from PolReg import PolReg
from Quadrado import Quadrado
from TrianguloEq import TrianguloEq


def main():
    # Referencia p_pol_reg para PolReg
    p_pol_reg = None

    # Perguntado ao usuario que tipo de objeto ele quer criar
    print("Digite qual tipo de objeto você quer criar:")
    print("[P] Polígono Regular Genérico\t [T] Triângulo\t [Q] Quadrado")
    opcao = input()
    # cin >> char le apenas um caractere nao-branco
    opcao = opcao.strip()[0] if opcao.strip() else ""

    # Perguntado tamanho dos lados
    tamanho = float(input("Digite o tamanho de cada lado: "))

    if opcao in ('Q', 'q'):
        # Instanciado o objeto alocado como quadrado
        p_pol_reg = Quadrado(tamanho)

    elif opcao in ('T', 't'):
        # Instanciado o objeto alocado como triangulo
        p_pol_reg = TrianguloEq(tamanho)

    else:
        # Perguntado numero de lados (se for poligono regular)
        lados = int(input("Digite quantos lados: "))

        # Instanciado o objeto alocado como poligono generico
        p_pol_reg = PolReg(lados, tamanho)

    # Chama polimorficamente o metodo de acordo com a classe do objeto
    area = p_pol_reg.calculaArea()
    # Caso a area nao for nula, imprime seu valor (operador ternario do C++)
    print((f"Area, " if area else "") +
          "Perimetro e Angulo interno do poligono respectivamente: ", end="")
    if area:
        print(f"{area:g}, ", end="")
    # Imprime os outros metodos exercitados na questao 30
    print(f"{p_pol_reg.calculaPerimetro():g}, "
          f"{p_pol_reg.calculaAnguloInterno():g}")


if __name__ == "__main__":
    main()
