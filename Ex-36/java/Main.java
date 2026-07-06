import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        List<Empregado> empregados = new ArrayList<>();
        Empregado pEmpregado = null;
        int qntDeEmpregados = 0;

        // Variaveis de controle
        int op, cont;
        float somaSalarios;

        // Variaveis para cadastro
        String nome;
        int CPF, horaTrabalhada;
        float bonus;

        // Programa
        System.out.print("Entre com a quantidade de empregados que deseja cadastrar:");
        qntDeEmpregados = scanner.nextInt();

        somaSalarios = 0;
        cont = 0;
        while (cont < qntDeEmpregados) {
            System.out.println("Entre com o indice do funcionario: ");
            System.out.println("1. Faxineiro");
            System.out.println("2. Gerente");
            op = scanner.nextInt();

            if (op != 1 && op != 2) {
                System.out.println("Indice invalido!");
            } else {
                System.out.print("Nome: ");
                nome = scanner.next();
                System.out.print("CPF: ");
                CPF = scanner.nextInt();
                System.out.print("Horas trabalhadas: ");
                horaTrabalhada = scanner.nextInt();

                if (op == 1) {
                    pEmpregado = new Faxineiro(nome, CPF);
                } else {
                    System.out.print("Bonus: ");
                    bonus = scanner.nextFloat();
                    pEmpregado = new Gerente(nome, CPF, bonus);
                }

                if (pEmpregado != null) {
                    // Insere na lista e soma o salario ao total
                    empregados.add(pEmpregado);
                    somaSalarios += pEmpregado.calculaSalario(horaTrabalhada);
                    System.out.println("Salario: R$ " + pEmpregado.calculaSalario(horaTrabalhada));
                    cont++;
                } else {
                    System.out.println("Nao foi possivel criar funcionario. Finalizando programa");
                    scanner.close();
                    return;
                }
            }
        }

        // Impressao dos dados dos funcionarios
        for (Empregado e : empregados) {
            e.mostraDados();
        }

        // Soma dos salarios
        System.out.println("Soma dos salarios: R$ " + somaSalarios);

        scanner.close();
    }
}
