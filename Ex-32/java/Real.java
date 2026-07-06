public class Real extends Complexo {
    public Real(double valor) {
        super(valor, 0.0);
    }

    public Real() {
        this(0.0);
    }

    public int sinal() {
        // Retorna 1 se o número for positivo e -1 se for negativo.
        if (real >= 0)
            return 1;
        else
            return -1;
    }
}
