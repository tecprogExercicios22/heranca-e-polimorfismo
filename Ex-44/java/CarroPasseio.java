public class CarroPasseio extends Veiculo {
    private char categoria;

    public CarroPasseio(double valor_locacao, double imposto, char categoria) {
        super(valor_locacao, imposto);
        this.categoria = categoria;
    }

    @Override
    public double valorDiaria() {
        double fator;
        switch (categoria) {
            case 'A':
                fator = 1.0;
                break;
            case 'B':
                fator = 1.2;
                break;
            case 'C':
                fator = 1.4;
                break;
            default:
                fator = 1.0;
                break;
        }
        return (valor_locacao + imposto) * fator;
    }

    public char getCategoria() {
        return categoria;
    }

    public void setCategoria(char categoria) {
        this.categoria = categoria;
    }
}
