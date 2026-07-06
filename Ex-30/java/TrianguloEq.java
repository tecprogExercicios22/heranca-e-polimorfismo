public class TrianguloEq extends PolReg {
    // Construtora não precisa de número de lados pois o triângulo já tem 3 lados por default
    public TrianguloEq(double tamlados) {
        super(3, tamlados);
    }

    public TrianguloEq() {
        this(0);
    }

    @Override
    public double calculaArea() {
        // Área = 3^(1/2)*l^2/4
        return Math.sqrt(3) * Math.pow(tam_lados, 2) / 4;
    }
}
