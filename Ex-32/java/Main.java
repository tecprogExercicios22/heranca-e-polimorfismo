public class Main {

    static void imprimeTipoReal(Real r) {
        System.out.print("Valor = " + r.getReal());
        System.out.print("\t sinal: ");
        if (r.sinal() == 1)
            System.out.println("Positivo");
        else
            System.out.println("Negativo");
    }

    static void imprimeTipoComplexo(Complexo c) {
        System.out.print("z = " + c.getReal());

        // Imprime parte imaginaria
        if (c.getImag() < 0)
            System.out.print(" " + c.getImag() + "i");
        else
            System.out.print(" +" + c.getImag() + "i");

        // Angulo e modulo
        System.out.print("\t Angulo: " + c.angulo());
        System.out.println("\t |z| = " + c.modulo());
    }

    public static void main(String[] args) {
        Real v1 = new Real(10.0);
        Real v2 = new Real(-5.0);

        Complexo c1 = new Complexo(0.0,  0.0);
        Complexo c2 = new Complexo(1.0,  0.0);
        Complexo c3 = new Complexo(3.0,  4.0);
        Complexo c4 = new Complexo(0.0,  1.0);
        Complexo c5 = new Complexo(-1.0, 1.0);
        Complexo c6 = new Complexo(-1.0, 0.0);
        Complexo c7 = new Complexo(-1.0, -1.0);
        Complexo c8 = new Complexo(0.0,  -1.0);
        Complexo c9 = new Complexo(1.0,  -1.0);

        imprimeTipoReal(v1);
        imprimeTipoReal(v2);

        imprimeTipoComplexo(c1);
        imprimeTipoComplexo(c2);
        imprimeTipoComplexo(c3);
        imprimeTipoComplexo(c4);
        imprimeTipoComplexo(c5);
        imprimeTipoComplexo(c6);
        imprimeTipoComplexo(c7);
        imprimeTipoComplexo(c8);
        imprimeTipoComplexo(c9);
    }
}
