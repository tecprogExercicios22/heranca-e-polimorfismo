public class CarroEsporte extends Carro {
    private double tam_spoiler, num_adesivos_tuning, pot_ext_turbo;

    public CarroEsporte(double consumo, double capacidade,
                        double tam_sp, double num_ad_tun, double pot_ex_tur) {
        super(consumo, capacidade);
        this.tam_spoiler = tam_sp;
        this.num_adesivos_tuning = num_ad_tun;
        this.pot_ext_turbo = pot_ex_tur;
    }

    @Override
    public double andar(double distancia) {
        // Consome 50% de combustível a mais
        double consumoLitros = 1.5 * distancia / this.consumo;
        if (consumoLitros <= this.combustivel) {
            // Caso tenha suficiente combustível.
            this.combustivel -= consumoLitros;
            return distancia;
        } else {
            // Caso NÃO tenha suficiente combustível calcula quantos km conseguiu andar.
            double distanciaPercorrida = this.combustivel * this.consumo;
            this.combustivel = 0;
            return distanciaPercorrida;
        }
    }

    public double acelerar() {
        // Gasta 1 litro na acelerada
        this.combustivel -= 1.0;
        // Simulando ronco do motor
        System.out.println("Vrooom vrooom!");
        return this.combustivel;
    }

    public double getTamSpoiler() {
        return tam_spoiler;
    }

    public double getNumAdesivosTuning() {
        return num_adesivos_tuning;
    }

    public double getPotExtTurbo() {
        return pot_ext_turbo;
    }
}
