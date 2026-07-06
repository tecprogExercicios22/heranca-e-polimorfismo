public class Main {
    public static void main(String[] args) {
        // Cria quadrados de tamanhos de lados 2 e 4
        Quadrado quadrado_1 = new Quadrado(2);
        Quadrado quadrado_2 = new Quadrado(4);

        // Cria triangulos equilateros de tamanhos de lados 3 e 6
        TrianguloEq triangulo_1 = new TrianguloEq(3);
        TrianguloEq triangulo_2 = new TrianguloEq(6);

        // Informa dados do quadrado de tamanho de lado 2
        System.out.println("Quadrado 1, tamanho de cada lado = " + quadrado_1.getTamLados()
                + ": Perimetro = " + quadrado_1.calculaPerimetro()
                + ", Angulo Interno = " + quadrado_1.calculaAnguloInterno()
                + ", Area = " + quadrado_1.calculaArea());
        System.out.println();

        // Informa dados do quadrado de tamanho de lado 4
        System.out.println("Quadrado 2, tamanho de cada lado = " + quadrado_2.getNumLados()
                + ", tamanho de cada lado = " + quadrado_2.getTamLados()
                + ": Perimetro = " + quadrado_2.calculaPerimetro()
                + ", Angulo Interno = " + quadrado_2.calculaAnguloInterno()
                + ", Area = " + quadrado_2.calculaArea());
        System.out.println();

        // Informa dados do triangulo de tamanho de lado 3
        System.out.println("Triangulo 1, tamanho de cada lado = " + triangulo_1.getTamLados()
                + ": Perimetro = " + triangulo_1.calculaPerimetro()
                + ", Angulo Interno = " + triangulo_1.calculaAnguloInterno()
                + ", Area = " + triangulo_1.calculaArea());
        System.out.println();

        // Informa dados do triangulo de tamanho de lado 6
        System.out.println("Triangulo 2, tamanho de cada lado = " + triangulo_2.getTamLados()
                + ": Perimetro = " + triangulo_2.calculaPerimetro()
                + ", Angulo Interno = " + triangulo_2.calculaAnguloInterno()
                + ", Area = " + triangulo_2.calculaArea());
    }
}
