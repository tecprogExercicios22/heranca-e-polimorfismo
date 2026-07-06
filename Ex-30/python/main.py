from PolReg import PolReg
from Quadrado import Quadrado
from TrianguloEq import TrianguloEq


def main():
    # Cria poligonos regulares de 7 e 8 lados com 5 e 10 de tamanhos respectivos
    poligono_1 = PolReg(7, 5)
    poligono_2 = PolReg(8, 10)

    # Cria quadrados de tamanhos de lados 2 e 4
    quadrado_1 = Quadrado(2)
    quadrado_2 = Quadrado(4)

    # Cria triangulos equilateros de tamanhos de lados 3 e 6
    triangulo_1 = TrianguloEq(3)
    triangulo_2 = TrianguloEq(6)

    # Informa dados do poligono de lado 7
    print(f"Poligono de lado = {poligono_1.getNumLados():g}"
          f", tamanho de cada lado = {poligono_1.getTamLados():g}"
          f": Perimetro = {poligono_1.calculaPerimetro():g}"
          f", Angulo Interno = {poligono_1.calculaAnguloInterno():g}")
    print()

    # Informa dados do poligono de lado 8
    print(f"Poligono de lado = {poligono_2.getNumLados():g}"
          f", tamanho de cada lado = {poligono_2.getTamLados():g}"
          f": Perimetro = {poligono_2.calculaPerimetro():g}"
          f", Angulo Interno = {poligono_2.calculaAnguloInterno():g}")
    print()

    # Informa dados do quadrado de tamanho de lado 2
    print(f"Poligono de lado = {quadrado_1.getNumLados():g}"
          f", tamanho de cada lado = {quadrado_1.getTamLados():g}"
          f": Perimetro = {quadrado_1.calculaPerimetro():g}"
          f", Angulo Interno = {quadrado_1.calculaAnguloInterno():g}"
          f", Area = {quadrado_1.calculaArea():g}")
    print()

    # Informa dados do quadrado de tamanho de lado 4
    print(f"Poligono de lado = {quadrado_2.getNumLados():g}"
          f", tamanho de cada lado = {quadrado_2.getTamLados():g}"
          f": Perimetro = {quadrado_2.calculaPerimetro():g}"
          f", Angulo Interno = {quadrado_2.calculaAnguloInterno():g}"
          f", Area = {quadrado_2.calculaArea():g}")
    print()

    # Informa dados do triangulo de tamanho de lado 3
    print(f"Poligono de lado = {triangulo_1.getNumLados():g}"
          f", tamanho de cada lado = {triangulo_1.getTamLados():g}"
          f": Perimetro = {triangulo_1.calculaPerimetro():g}"
          f", Angulo Interno = {triangulo_1.calculaAnguloInterno():g}"
          f", Area = {triangulo_1.calculaArea():g}")
    print()

    # Informa dados do triangulo de tamanho de lado 6
    print(f"Poligono de lado = {triangulo_2.getNumLados():g}"
          f", tamanho de cada lado = {triangulo_2.getTamLados():g}"
          f": Perimetro = {triangulo_2.calculaPerimetro():g}"
          f", Angulo Interno = {triangulo_2.calculaAnguloInterno():g}"
          f", Area = {triangulo_2.calculaArea():g}")


if __name__ == "__main__":
    main()
