public class ContaPoupanca extends Conta {
    private static final double JUROS_CP = 0.2 / 100;

    public ContaPoupanca(int id) {
        super(id);
    }

    @Override
    public void aplicarJurosDiarios(int dias) {
        for (int i = 0; i < dias; i++) {
            saldo += JUROS_CP * saldo;
        }
    }
}
