from CarroEsporte import CarroEsporte


def main():
    ferrari = CarroEsporte(16, 60, 100, 15, 80)
    # Consumo: 16 quilometros por litro de combustivel (+ 50% do consumo)
    # Capacidade: 60 litros
    # Tamanho do Spoiler: 100
    # Numero de Adesivos Tuning: 15
    # Potencia Extra do Turbo: 80
    ferrari.abastecer(50)  # Abastece com 50 litros
    ferrari.andar(320)     # Anda 320 quilometros

    sobra = int(ferrari.getCombustivel())
    print(f"Litros restantes na Ferrari: {sobra}")

    # Informando os atributos do exercicio
    print(f"Tamanho do Spoiler na Ferrari: {ferrari.getTamSpoiler():g}")
    print(f"Numero de Adesivos Tuning na Ferrari: {ferrari.getNumAdesivosTuning():g}")
    print(f"Potencia Extra do Turbo na Ferrari: {ferrari.getPotExtTurbo():g}")

    # Acelerando para verificar quanto de combustivel e perdido
    ferrari.acelerar()
    print(f"Litros restantes na Ferrari: {ferrari.getCombustivel():g}")


if __name__ == "__main__":
    main()
