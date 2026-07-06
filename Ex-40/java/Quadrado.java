public class Quadrado extends PolReg {

    public Quadrado(double tamlados) {
        super(4, tamlados);
    }

    public Quadrado() {
        this(0);
    }

    @Override
    public double calculaArea() {
        // Area = l^2
        return tam_lados * tam_lados;
    }
}
