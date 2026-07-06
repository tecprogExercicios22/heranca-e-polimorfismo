class PolReg:
    # Classe base tem atributos protegidos (_) para que as
    # classes derivadas possam acessa-los.
    def __init__(self, numlados: int = 0, tamlados: float = 0):
        # Inicializa os valores dos atributos passados por parametro.
        self._num_lados = numlados
        self._tam_lados = tamlados

    # Gets necessarios para informar os atributos
    def getNumLados(self) -> int:
        return self._num_lados

    def getTamLados(self) -> float:
        return self._tam_lados

    def calculaPerimetro(self) -> float:
        # Perimetro = n * l
        return self._num_lados * self._tam_lados

    def calculaAnguloInterno(self) -> int:
        # Angulo Interno = (n - 2) * 180
        return (self._num_lados - 2) * 180

    # Polimorfisa a classe, retornando 0 por nao existir forma de calcular
    # a area de um poligono regular generico.
    def calculaArea(self) -> float:
        return 0
