import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        Empregado empregado = null;
        String nome, cargo;
        int op, CPF, horaTrabalhada;
        float bonus;

        System.out.println("Entre com o indice do funcionario: ");
        System.out.println("1. Faxineiro");
        System.out.println("2. Empregado");
        System.out.println("3. Gerente");
        op = scanner.nextInt();

        if (op < 1 || op > 3) {
            System.out.println("Indice invalido. Finalizando programa!");
        } else {
            System.out.print("Nome: ");
            nome = scanner.next();
            System.out.print("CPF: ");
            CPF = scanner.nextInt();
            System.out.print("Horas trabalhadas: ");
            horaTrabalhada = scanner.nextInt();

            if (op == 1) {
                empregado = new Faxineiro(nome, CPF);
            } else if (op == 2) {
                System.out.print("Cargo: ");
                cargo = scanner.next();
                empregado = new Empregado(nome, CPF, cargo);
            } else {
                System.out.print("Bonus: ");
                bonus = scanner.nextFloat();
                empregado = new Gerente(nome, CPF, bonus);
            }

            if (empregado != null) {
                empregado.mostraDados();
                System.out.println("Salario: R$ " + empregado.calculaSalario(horaTrabalhada));
            } else {
                System.out.println("Nao foi possivel criar o funcionario!");
            }
        }

        scanner.close();
    }
}
