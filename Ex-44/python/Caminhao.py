from Veiculo import Veiculo


class Caminhao(Veiculo):
    def __init__(self, valor_locacao: float, imposto: float, eixos: int):
        super().__init__(valor_locacao, imposto)
        self.__eixos = eixos

    def valorDiaria(self) -> float:
        return (self._valor_locacao + self._imposto) * (1 + self.__eixos * 0.10)
