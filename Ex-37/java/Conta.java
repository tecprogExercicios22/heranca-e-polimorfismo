public abstract class Conta {
    protected double saldo;
    protected int conta;

    public Conta(int id) {
        this.conta = id;
        this.saldo = 0;
    }

    public void depositar(double quantia) {
        if (quantia <= 0.0)
            return;
        saldo += quantia;
    }

    public double getSaldo() {
        return saldo;
    }

    public boolean sacar(double quantia) {
        if (saldo - quantia < 0.0)
            return false;
        saldo -= quantia;
        return true;
    }

    public abstract void aplicarJurosDiarios(int dias);

    public int getNumeroConta() {
        return conta;
    }
}
