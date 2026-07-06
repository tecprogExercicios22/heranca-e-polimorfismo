from Veiculo import Veiculo


class Utilitario(Veiculo):
    def __init__(self, valor_locacao: float, imposto: float, capacidade_carga: float):
        super().__init__(valor_locacao, imposto)
        self.__capacidade_carga = capacidade_carga

    def valorDiaria(self) -> float:
        return (self._valor_locacao + self._imposto) + (self.__capacidade_carga * 0.01)
