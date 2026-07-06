public class Main {
    public static void main(String[] args) {
        CarroEsporte ferrari = new CarroEsporte(16, 60, 100, 15, 80);
        /*
          Consumo: 16 quilômetros por litro de combustível (+ 50% do consumo)
          Capacidade: 60 litros
          Tamanho do Spoiler: 100
          Número de Adesivos Tuning: 15
          Potência Extra do Turbo: 80
        */
        ferrari.abastecer(50); // Abastece com 50 litros
        ferrari.andar(320);    // Anda 320 quilômetros

        int sobra = (int) ferrari.getCombustivel();
        System.out.println("Litros restantes na Ferrari: " + sobra);

        // Informando os atributos do exercício
        System.out.println("Tamanho do Spoiler na Ferrari: " + ferrari.getTamSpoiler());
        System.out.println("Número de Adesivos Tuning na Ferrari: " + ferrari.getNumAdesivosTuning());
        System.out.println("Potência Extra do Turbo na Ferrari: " + ferrari.getPotExtTurbo());

        // Acelerando para verificar quanto de combustível é perdido
        ferrari.acelerar();
        System.out.println("Litros restantes na Ferrari: " + ferrari.getCombustivel());
    }
}
