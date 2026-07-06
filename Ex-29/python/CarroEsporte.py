from Carro import Carro


class CarroEsporte(Carro):
    def __init__(self, consumo: float, capacidade: float,
                 tam_sp: float, num_ad_tun: float, pot_ex_tur: float):
        super().__init__(consumo, capacidade)
        self.__tam_spoiler = tam_sp
        self.__num_adesivos_tuning = num_ad_tun
        self.__pot_ext_turbo = pot_ex_tur

    def andar(self, distancia: float) -> float:
        # Resta o combustivel consumido para andar a distancia solicitada.
        # Consome 50% de combustivel a mais
        consumo = 1.5 * distancia / self._consumo  # km / (km/litro) = litros consumidos
        if consumo <= self._combustivel:
            # Caso tenha combustivel suficiente.
            self._combustivel -= consumo
            return distancia
        else:
            # Caso NAO tenha combustivel suficiente calcula quantos km conseguiu andar.
            distancia_percorrida = self._combustivel * self._consumo  # litros * (km/litros) = km percorridos
            self._combustivel = 0  # Deixa o tanque de combustivel vazio.
            return distancia_percorrida

    def acelerar(self) -> float:
        # Gasta 1 litro na acelerada
        self._combustivel -= 1.0
        # Simulando ronco do motor
        print("Vrooom vrooom!")
        return self._combustivel

    def getTamSpoiler(self) -> float:
        return self.__tam_spoiler

    def getNumAdesivosTuning(self) -> float:
        return self.__num_adesivos_tuning

    def getPotExtTurbo(self) -> float:
        return self.__pot_ext_turbo
