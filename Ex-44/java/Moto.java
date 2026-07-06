public class Moto extends Veiculo {
    private int cilindradas;

    public Moto(double valor_locacao, double imposto, int cilindradas) {
        super(valor_locacao, imposto);
        this.cilindradas = cilindradas;
    }

    public Moto(double valor_locacao, double imposto) {
        this(valor_locacao, imposto, 125);
    }

    @Override
    public double valorDiaria() {
        return (valor_locacao + imposto) + ((cilindradas / 125.0) * 5.0);
    }

    public int getCilindradas() {
        return cilindradas;
    }

    public void setCilindradas(int cilindradas) {
        this.cilindradas = cilindradas;
    }
}
