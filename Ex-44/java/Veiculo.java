public abstract class Veiculo {
    protected double valor_locacao;
    protected double imposto;

    public Veiculo(double valor_locacao, double imposto) {
        this.valor_locacao = valor_locacao;
        this.imposto = imposto;
    }

    public abstract double valorDiaria();

    public void imprimir() {
        System.out.println("Valor da locacao: " + valor_locacao);
        System.out.println("Imposto: " + imposto);
        System.out.println("Valor da diaria: " + valorDiaria());
    }

    public double getValorLocacao() {
        return valor_locacao;
    }

    public void setValorLocacao(double valor_locacao) {
        this.valor_locacao = valor_locacao;
    }

    public double getImposto() {
        return imposto;
    }

    public void setImposto(double imposto) {
        this.imposto = imposto;
    }
}
