class Carro:
    # Atributos consumo, capacidade e combustivel sao protegidos (_)
    # para que a classe CarroEsporte derive de Carro e os acesse.
    def __init__(self, consumo: float, capacidade: float):
        self._consumo = consumo
        self._capacidade = capacidade
        self._combustivel = 0.0

    def abastecer(self, quantidade: float) -> float:
        # Verifica que nao ultrapasse a capacidade de combustivel do carro.
        if self._combustivel + quantidade <= self._capacidade:
            # Caso nao ultrapasse a capacidade do carro.
            self._combustivel += quantidade
            return quantidade
        else:
            # Caso ultrapasse a capacidade do carro. Calcula a quantidade para encher o tanque.
            quantidade_abastecida = self._capacidade - self._combustivel
            self._combustivel += self._capacidade
            return quantidade_abastecida

    def andar(self, distancia: float) -> float:
        # Resta o combustivel consumido para andar a distancia solicitada.
        consumo = distancia / self._consumo  # km / (km/litro) = litros consumidos
        if consumo <= self._combustivel:
            # Caso tenha combustivel suficiente.
            self._combustivel -= consumo
            return distancia
        else:
            # Caso NAO tenha combustivel suficiente calcula quantos km conseguiu andar.
            distancia_percorrida = self._combustivel * self._consumo  # litros * (km/litros) = km percorridos
            self._combustivel = 0  # Deixa o tanque de combustivel vazio.
            return distancia_percorrida

    def getCombustivel(self) -> float:
        return self._combustivel
