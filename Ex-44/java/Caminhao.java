public class Caminhao extends Veiculo {
    private int eixos;

    public Caminhao(double valor_locacao, double imposto, int eixos) {
        super(valor_locacao, imposto);
        this.eixos = eixos;
    }

    @Override
    public double valorDiaria() {
        return (valor_locacao + imposto) * (1 + eixos * 0.10);
    }

    public int getEixos() {
        return eixos;
    }

    public void setEixos(int eixos) {
        this.eixos = eixos;
    }
}
