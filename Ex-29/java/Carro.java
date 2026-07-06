public class Carro {
    protected double consumo, capacidade, combustivel;

    public Carro(double consumo, double capacidade) {
        this.consumo = consumo;
        this.capacidade = capacidade;
        this.combustivel = 0;
    }

    public double abastecer(double quantidade) {
        // Verifica que não sobrepasse a capacidade de combustível do carro.
        if (this.combustivel + quantidade <= this.capacidade) {
            // Caso não ultrapasse a capacidade do carro.
            this.combustivel += quantidade;
            return quantidade;
        } else {
            // Caso ultrapasse a capacidade do carro. Calculamos a quantidade para encher o tanque.
            double quantidadeAbastecida = this.capacidade - this.combustivel;
            this.combustivel = this.capacidade;
            return quantidadeAbastecida;
        }
    }

    public double andar(double distancia) {
        // Resta o combustível consumido para andar a distância solicitada.
        double consumoLitros = distancia / this.consumo; // km / (km/litro) = litros consumidos
        if (consumoLitros <= this.combustivel) {
            // Caso tenha suficiente combustível.
            this.combustivel -= consumoLitros;
            return distancia;
        } else {
            // Caso NÃO tenha suficiente combustível calcula quantos km conseguiu andar.
            double distanciaPercorrida = this.combustivel * this.consumo; // litros * (km/litros) = km percorridos
            this.combustivel = 0; // Deixa o tanque de combustível vazio.
            return distanciaPercorrida;
        }
    }

    public double getCombustivel() {
        return this.combustivel;
    }
}
