public class PolReg {
    // Classe base tem atributos protegidos
    protected int num_lados;
    protected double tam_lados;

    // Valores de atributos com número 0 por default
    public PolReg(int numlados, double tamlados) {
        this.num_lados = numlados;
        this.tam_lados = tamlados;
    }

    public PolReg() {
        this(0, 0);
    }

    // Gets necessários para informar os atributos
    public int getNumLados() { return num_lados; }
    public double getTamLados() { return tam_lados; }

    // Retornam cálculos
    public double calculaPerimetro() {
        // Perímetro = n * l
        return num_lados * tam_lados;
    }

    public int calculaAnguloInterno() {
        // Ângulo Interno = (n - 2) * 180
        return (num_lados - 2) * 180;
    }

    // Polimorfisa a classe, retornando 0 por não existir forma de calcular a área de um polígono regular genérico
    public double calculaArea() { return 0; }
}
