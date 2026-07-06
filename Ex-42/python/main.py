import sys

from Classificavel import Classificavel
from PolReg import PolReg
from Quadrado import Quadrado
from TrianguloEq import TrianguloEq


# Le o proximo token da entrada, separado por espacos em branco,
# equivalente ao operador cin >> do C++.
_tokens = []


def _ler_token() -> str:
    global _tokens
    while not _tokens:
        linha = sys.stdin.readline()
        if not linha:
            raise EOFError("Fim da entrada")
        _tokens = linha.split()
    return _tokens.pop(0)


class Principal:
    @staticmethod
    def __trocar(conj, i: int, j: int) -> None:
        temp = conj[i]
        conj[i] = conj[j]
        conj[j] = temp

    @staticmethod
    def __particionar(conj, baixo: int, alto: int) -> int:
        pivo = conj[alto]
        i = baixo - 1

        for j in range(baixo, alto):
            if not conj[j].maiorQue(pivo):
                i += 1
                Principal.__trocar(conj, i, j)
        Principal.__trocar(conj, i + 1, alto)
        return i + 1

    @staticmethod
    def __quickSort(conj, baixo: int, alto: int) -> None:
        if baixo < alto:
            pi = Principal.__particionar(conj, baixo, alto)

            Principal.__quickSort(conj, baixo, pi - 1)
            Principal.__quickSort(conj, pi + 1, alto)

    @staticmethod
    def classifica(conj, tamanho: int) -> None:
        if tamanho <= 1:
            return

        Principal.__quickSort(conj, 0, tamanho - 1)


def criarPoligono(num_lados: int, tam_lado: float, cor: str) -> PolReg:
    if num_lados == 3:
        return TrianguloEq(tam_lado, cor)
    elif num_lados == 4:
        return Quadrado(tam_lado, cor)
    else:
        print("Numero de lados nao suportado. Criando triangulo por padrao.")
        return TrianguloEq(tam_lado, cor)


def main():
    NUM_POLIGONOS = 5
    poligonos = [None] * NUM_POLIGONOS

    print("=== CRIACAOO DE POLIGONOS REGULARES ===")

    for i in range(NUM_POLIGONOS):
        print(f"Poligono {i + 1}:")
        print("Numero de lados: ", end="")
        numLados = int(_ler_token())
        print("Tamanho do lado: ", end="")
        tamLado = float(_ler_token())
        print("Cor: ", end="")
        cor = _ler_token()

        poligonos[i] = criarPoligono(numLados, tamLado, cor)
        print()

    Principal.classifica(poligonos, NUM_POLIGONOS)

    print("=== POLIGONOS CLASSIFICADOS POR AREA CRESCENTE ===")

    for i in range(NUM_POLIGONOS):
        poligono = poligonos[i]
        if isinstance(poligono, PolReg):
            print(f"Poligono {i + 1}: ", end="")
            print(f"Cor = {poligono.getCor()}, ", end="")
            print(f"Numero de lados = {poligono.getNumLados()}, ", end="")
            print(f"Area = {poligono.calculaArea():.2f}")


if __name__ == "__main__":
    main()
