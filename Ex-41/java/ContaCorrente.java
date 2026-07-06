public class ContaCorrente {
    protected double saldo;

    public ContaCorrente() {
        this.saldo = 0.0;
    }

    public void depositar(final double valor) {
        if (valor > 0.0) {
            this.saldo += valor;
        } else {
            System.out.println("Valor de deposito invalido!");
        }
    }

    public void sacar(final double valor) {
        double taxa = valor * 0.05; // 5% de taxa sobre o valor sacado

        if (valor < 0.0) {
            System.out.println("Valor de saque invalido");
        } else if (valor + taxa > saldo) {
            System.out.println("Saldo insuficiente para saque!");
        } else {
            saldo -= valor + taxa;
        }
    }

    public double getSaldo() {
        return this.saldo;
    }
}
