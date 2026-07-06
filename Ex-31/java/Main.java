import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        // Declarada uma referência pPolReg para PolReg
        PolReg pPolReg;

        // Perguntado ao usuário que tipo de objeto ele quer criar
        System.out.println("Digite qual tipo de objeto você quer criar:");
        System.out.println("[P] Polígono Regular Genérico\t [T] Triângulo\t [Q] Quadrado");
        char opcao = scanner.next().charAt(0);

        // Perguntado tamanho dos lados
        System.out.print("Digite o tamanho de cada lado: ");
        double tamanho = scanner.nextDouble();

        if (opcao == 'Q' || opcao == 'q') {
            // Instanciado o objeto alocado como quadrado
            pPolReg = new Quadrado(tamanho);
        } else if (opcao == 'T' || opcao == 't') {
            // Instanciado o objeto alocado como triângulo
            pPolReg = new TrianguloEq(tamanho);
        } else {
            // Perguntado número de lados (se for polígono regular)
            System.out.print("Digite quantos lados: ");
            int lados = scanner.nextInt();
            // Instanciado o objeto alocado como polígono genérico
            pPolReg = new PolReg(lados, tamanho);
        }

        // Cria variável area que chama polimorficamente o polígono de acordo com sua classe
        double area = pPolReg.calculaArea();
        // Caso a área não for nula, utiliza o operador ternário para imprimir seu valor
        System.out.print((area != 0 ? "Area, " : "") + "Perimetro e Angulo interno do poligono respectivamente: ");
        if (area != 0) {
            System.out.print(area + ", ");
        }
        // Imprime os outros métodos exercitados na questão 30
        System.out.println(pPolReg.calculaPerimetro() + ", " + pPolReg.calculaAnguloInterno());

        scanner.close();
    }
}
