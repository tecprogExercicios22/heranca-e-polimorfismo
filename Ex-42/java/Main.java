import java.util.Scanner;

public class Main {

    private static void trocar(Classificavel[] conj, int i, int j) {
        Classificavel temp = conj[i];
        conj[i] = conj[j];
        conj[j] = temp;
    }

    private static int particionar(Classificavel[] conj, int baixo, int alto) {
        Classificavel pivo = conj[alto];
        int i = baixo - 1;

        for (int j = baixo; j < alto; j++) {
            if (!conj[j].maiorQue(pivo)) {
                i++;
                trocar(conj, i, j);
            }
        }
        trocar(conj, i + 1, alto);
        return i + 1;
    }

    private static void quickSort(Classificavel[] conj, int baixo, int alto) {
        if (baixo < alto) {
            int pi = particionar(conj, baixo, alto);
            quickSort(conj, baixo, pi - 1);
            quickSort(conj, pi + 1, alto);
        }
    }

    public static void classifica(Classificavel[] conj, int tamanho) {
        if (tamanho <= 1) return;
        quickSort(conj, 0, tamanho - 1);
    }

    private static PolReg criarPoligono(int numLados, double tamLado, String cor) {
        switch (numLados) {
            case 3:
                return new TrianguloEq(tamLado, cor);
            case 4:
                return new Quadrado(tamLado, cor);
            default:
                System.out.println("Numero de lados nao suportado. Criando triangulo por padrao.");
                return new TrianguloEq(tamLado, cor);
        }
    }

    public static void main(String[] args) {
        final int NUM_POLIGONOS = 5;
        Classificavel[] poligonos = new Classificavel[NUM_POLIGONOS];

        Scanner sc = new Scanner(System.in);

        System.out.println("=== CRIACAO DE POLIGONOS REGULARES ===");

        for (int i = 0; i < NUM_POLIGONOS; i++) {
            System.out.println("Poligono " + (i + 1) + ":");
            System.out.print("Numero de lados: ");
            int numLados = sc.nextInt();
            System.out.print("Tamanho do lado: ");
            double tamLado = sc.nextDouble();
            System.out.print("Cor: ");
            String cor = sc.next();

            poligonos[i] = criarPoligono(numLados, tamLado, cor);
            System.out.println();
        }

        classifica(poligonos, NUM_POLIGONOS);

        System.out.println("=== POLIGONOS CLASSIFICADOS POR AREA CRESCENTE ===");

        for (int i = 0; i < NUM_POLIGONOS; i++) {
            if (poligonos[i] instanceof PolReg poligono) {
                System.out.printf("Poligono %d: Cor = %s, Numero de lados = %d, Area = %.2f%n",
                        (i + 1), poligono.getCor(), poligono.getNumLados(), poligono.calculaArea());
            }
        }

        sc.close();
    }
}
