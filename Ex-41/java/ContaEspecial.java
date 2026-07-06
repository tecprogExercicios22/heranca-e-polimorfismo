public class ContaEspecial extends ContaCorrente {

    public ContaEspecial() {
        super();
    }

    @Override
    public void sacar(final double valor) {
        double taxa = valor * 0.01; // 1% de taxa sobre o valor sacado

        if (valor < 0.0) {
            System.out.println("Valor de saque invalido");
        } else if (valor + taxa > saldo) {
            System.out.println("Saldo insuficiente para saque!");
        } else {
            saldo -= valor + taxa;
        }
    }
}
