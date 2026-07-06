from Caminhao import Caminhao
from CarroPasseio import CarroPasseio
from Moto import Moto
from Utilitario import Utilitario


def main():
    veiculos = []

    veiculos.append(Caminhao(200.0, 50.0, 4))
    veiculos.append(CarroPasseio(100.0, 20.0, 'A'))
    veiculos.append(CarroPasseio(100.0, 20.0, 'B'))
    veiculos.append(CarroPasseio(100.0, 20.0, 'C'))
    veiculos.append(Utilitario(150.0, 30.0, 1000))
    veiculos.append(Moto(50.0, 10.0, 125))
    veiculos.append(Moto(50.0, 10.0, 250))

    for veiculo in veiculos:
        veiculo.imprimir()
        print()


if __name__ == "__main__":
    main()
