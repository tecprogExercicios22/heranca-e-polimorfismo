from Quadrado import Quadrado
from TrianguloEq import TrianguloEq


def main():
    # Cria quadrados de tamanhos de lados 2 e 4
    quadrado_1 = Quadrado(2)
    quadrado_2 = Quadrado(4)

    # Cria triangulos equilateros de tamanhos de lados 3 e 6
    triangulo_1 = TrianguloEq(3)
    triangulo_2 = TrianguloEq(6)

    # Informa dados do quadrado de tamanho de lado 2
    print(f"Quadrado 1, tamanho de cada lado = {quadrado_1.getTamLados():g}"
          f": Perimetro = {quadrado_1.calculaPerimetro():g}"
          f", Angulo Interno = {quadrado_1.calculaAnguloInterno():g}"
          f", Area = {quadrado_1.calculaArea():g}\n")

    # Informa dados do quadrado de tamanho de lado 4
    # (no original o primeiro campo usa getNumLados, mantido fielmente)
    print(f"Quadrado 2, tamanho de cada lado = {quadrado_2.getNumLados():g}"
          f", tamanho de cada lado = {quadrado_2.getTamLados():g}"
          f": Perimetro = {quadrado_2.calculaPerimetro():g}"
          f", Angulo Interno = {quadrado_2.calculaAnguloInterno():g}"
          f", Area = {quadrado_2.calculaArea():g}\n")

    # Informa dados do triangulo de tamanho de lado 3
    print(f"Triangulo 1, tamanho de cada lado = {triangulo_1.getTamLados():g}"
          f": Perimetro = {triangulo_1.calculaPerimetro():g}"
          f", Angulo Interno = {triangulo_1.calculaAnguloInterno():g}"
          f", Area = {triangulo_1.calculaArea():g}\n")

    # Informa dados do triangulo de tamanho de lado 6
    print(f"Triangulo 2, tamanho de cada lado = {triangulo_2.getTamLados():g}"
          f": Perimetro = {triangulo_2.calculaPerimetro():g}"
          f", Angulo Interno = {triangulo_2.calculaAnguloInterno():g}"
          f", Area = {triangulo_2.calculaArea():g}")


if __name__ == "__main__":
    main()
