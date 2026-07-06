public class Main {
    public static void main(String[] args) {
        ContaCorrente contaCorrente = new ContaCorrente();
        ContaEspecial contaEspecial = new ContaEspecial();
        double valor;

        valor = 1000.0;
        System.out.println("Valor depositado em ambas contas: R$ " + valor);
        contaCorrente.depositar(valor);
        contaEspecial.depositar(valor);

        valor = 100.0;
        System.out.println("Valor sacado em ambas contas: R$ " + valor);
        contaEspecial.sacar(valor);
        contaCorrente.sacar(valor);

        System.out.println("Saldo conta corrente apos o saque: R$: " + contaCorrente.getSaldo());
        System.out.println("Saldo conta especial apos o saque: R$: " + contaEspecial.getSaldo());
    }
}
