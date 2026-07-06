public class Quadrado extends PolReg {
    // Construtora não precisa de número de lados pois o quadrado já tem 4 lados por default
    public Quadrado(double tamlados) {
        super(4, tamlados);
    }

    public Quadrado() {
        this(0);
    }

    @Override
    public double calculaArea() {
        // Área = l^2 = l * l
        return tam_lados * tam_lados;
    }
}
