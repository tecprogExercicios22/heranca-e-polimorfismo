import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class Banco {
    private List<Conta> contas = new ArrayList<>();
    private static int idConta = 0;
    private Scanner scanner;

    public Banco(Scanner scanner) {
        this.scanner = scanner;
        exec();
    }

    private void exec() {
        int opcao = 1;
        while (opcao != 0) {
            opcao = menuPrincipal();
            switch (opcao) {
                case 1: criarNovaConta(); break;
                case 2: lerSaldo(); break;
                case 3: depositarEmConta(); break;
                case 4: sacar(); break;
                case 5: aplicarJuros(); break;
                default: break;
            }
        }
    }

    private int menuPrincipal() {
        int opcao = -1;
        while (opcao < 0 || opcao > 5) {
            System.out.println("===================== MENU =====================");
            System.out.println("1 - Criar nova conta");
            System.out.println("2 - Ler saldo de conta");
            System.out.println("3 - Depositar");
            System.out.println("4 - Sacar");
            System.out.println("5 - Aplicar juros diarios");
            System.out.println("0 - Sair");
            System.out.print("Selecione uma opcao: ");
            if (scanner.hasNextInt()) {
                opcao = scanner.nextInt();
            } else {
                scanner.next();
            }
        }
        return opcao;
    }

    private void criarNovaConta() {
        int opcao = 0;
        while (opcao != 1 && opcao != 2) {
            System.out.println("================== NOVA CONTA ==================");
            System.out.println("1 - Criar nova conta corrente");
            System.out.println("2 - Criar nova conta poupanca");
            System.out.print("Selecione uma opcao: ");
            if (scanner.hasNextInt()) {
                opcao = scanner.nextInt();
            } else {
                scanner.next();
            }
        }

        Conta novaConta = null;
        if (opcao == 1) {
            novaConta = new ContaCorrente(idConta++);
            contas.add(novaConta);
            System.out.printf("Nova conta criada com id %04d%n", novaConta.getNumeroConta());
        } else {
            novaConta = new ContaPoupanca(idConta++);
            contas.add(novaConta);
            System.out.printf("Nova conta criada com id %04d%n", novaConta.getNumeroConta());
        }
    }

    private void lerSaldo() {
        Conta conta = encontraConta();
        if (conta != null)
            System.out.printf("Saldo da conta: %.2f%n", conta.getSaldo());
    }

    private void depositarEmConta() {
        Conta conta = encontraConta();
        if (conta != null) {
            System.out.print("Digite a quantidade a depositar: ");
            if (scanner.hasNextDouble()) {
                double quantia = scanner.nextDouble();
                if (quantia <= 0.0) {
                    System.out.println("Quantia invalida, operacao nao sucedida!");
                } else {
                    conta.depositar(quantia);
                    System.out.println("Sucesso!");
                }
            } else {
                scanner.next();
                System.out.println("Valor invalido!");
            }
        }
    }

    private void sacar() {
        Conta conta = encontraConta();
        if (conta != null) {
            System.out.print("Digite a quantidade a sacar: ");
            if (scanner.hasNextDouble()) {
                double quantia = scanner.nextDouble();
                if (conta.sacar(quantia))
                    System.out.println("Sucesso!");
                else
                    System.out.println("Saldo insuficiente, operacao nao realizada!");
            } else {
                scanner.next();
                System.out.println("Valor invalido!");
            }
        }
    }

    private void aplicarJuros() {
        int dias = -1;
        while (dias <= 0) {
            System.out.print("Informe o numero de dias para aplicar os juros: ");
            if (scanner.hasNextInt()) {
                dias = scanner.nextInt();
            } else {
                scanner.next();
            }
        }
        for (Conta c : contas) {
            c.aplicarJurosDiarios(dias);
        }
    }

    private Conta encontraConta() {
        int id = -1;
        while (id < 0) {
            System.out.print("Informe o numero da conta: ");
            if (scanner.hasNextInt()) {
                id = scanner.nextInt();
            } else {
                scanner.next();
            }
        }
        for (Conta c : contas) {
            if (c.getNumeroConta() == id)
                return c;
        }
        System.out.println("Conta nao encontrada!");
        return null;
    }
}
