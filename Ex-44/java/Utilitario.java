public class Utilitario extends Veiculo {
    private double capacidade_carga;

    public Utilitario(double valor_locacao, double imposto, double capacidade_carga) {
        super(valor_locacao, imposto);
        this.capacidade_carga = capacidade_carga;
    }

    @Override
    public double valorDiaria() {
        return (valor_locacao + imposto) + (capacidade_carga * 0.01);
    }

    public double getCapacidadeCarga() {
        return capacidade_carga;
    }

    public void setCapacidadeCarga(double capacidade_carga) {
        this.capacidade_carga = capacidade_carga;
    }
}
