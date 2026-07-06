from Veiculo import Veiculo


class Moto(Veiculo):
    # Caso a cilindrada nao seja informada, assume-se 125cc.
    def __init__(self, valor_locacao: float, imposto: float, cilindradas: int = 125):
        super().__init__(valor_locacao, imposto)
        self.__cilindradas = cilindradas

    def valorDiaria(self) -> float:
        return (self._valor_locacao + self._imposto) + ((self.__cilindradas / 125.0) * 5.0)
