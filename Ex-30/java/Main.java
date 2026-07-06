public class Main {
    public static void main(String[] args) {
        // Cria polígonos regulares de 7 e 8 lados com 5 e 10 de tamanhos respectivos
        PolReg poligono_1 = new PolReg(7, 5);
        PolReg poligono_2 = new PolReg(8, 10);

        // Cria quadrados de tamanhos de lados 2 e 4
        Quadrado quadrado_1 = new Quadrado(2);
        Quadrado quadrado_2 = new Quadrado(4);

        // Cria triângulos equiláteros de tamanhos de lados 3 e 6
        TrianguloEq triangulo_1 = new TrianguloEq(3);
        TrianguloEq triangulo_2 = new TrianguloEq(6);

        // Informa dados do polígono de lado 7
        System.out.println("Poligono de lado = " + poligono_1.getNumLados()
                + ", tamanho de cada lado = " + poligono_1.getTamLados()
                + ": Perimetro = " + poligono_1.calculaPerimetro()
                + ", Angulo Interno = " + poligono_1.calculaAnguloInterno());
        System.out.println();

        // Informa dados do polígono de lado 8
        System.out.println("Poligono de lado = " + poligono_2.getNumLados()
                + ", tamanho de cada lado = " + poligono_2.getTamLados()
                + ": Perimetro = " + poligono_2.calculaPerimetro()
                + ", Angulo Interno = " + poligono_2.calculaAnguloInterno());
        System.out.println();

        // Informa dados do quadrado de tamanho de lado 2
        System.out.println("Poligono de lado = " + quadrado_1.getNumLados()
                + ", tamanho de cada lado = " + quadrado_1.getTamLados()
                + ": Perimetro = " + quadrado_1.calculaPerimetro()
                + ", Angulo Interno = " + quadrado_1.calculaAnguloInterno()
                + ", Area = " + quadrado_1.calculaArea());
        System.out.println();

        // Informa dados do quadrado de tamanho de lado 4
        System.out.println("Poligono de lado = " + quadrado_2.getNumLados()
                + ", tamanho de cada lado = " + quadrado_2.getTamLados()
                + ": Perimetro = " + quadrado_2.calculaPerimetro()
                + ", Angulo Interno = " + quadrado_2.calculaAnguloInterno()
                + ", Area = " + quadrado_2.calculaArea());
        System.out.println();

        // Informa dados do triângulo de tamanho de lado 3
        System.out.println("Poligono de lado = " + triangulo_1.getNumLados()
                + ", tamanho de cada lado = " + triangulo_1.getTamLados()
                + ": Perimetro = " + triangulo_1.calculaPerimetro()
                + ", Angulo Interno = " + triangulo_1.calculaAnguloInterno()
                + ", Area = " + triangulo_1.calculaArea());
        System.out.println();

        // Informa dados do triângulo de tamanho de lado 6
        System.out.println("Poligono de lado = " + triangulo_2.getNumLados()
                + ", tamanho de cada lado = " + triangulo_2.getTamLados()
                + ": Perimetro = " + triangulo_2.calculaPerimetro()
                + ", Angulo Interno = " + triangulo_2.calculaAnguloInterno()
                + ", Area = " + triangulo_2.calculaArea());
    }
}
