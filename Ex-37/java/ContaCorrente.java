public class ContaCorrente extends Conta {
    private static final double LIMITE = 1000.00;
    private static final double JUROS_CC = 0.1 / 100;

    public ContaCorrente(int id) {
        super(id);
    }

    @Override
    public void aplicarJurosDiarios(int dias) {
        for (int i = 0; i < dias; i++) {
            double excedente = saldo - LIMITE;
            if (excedente > 0)
                saldo -= JUROS_CC * excedente;
        }
    }
}
