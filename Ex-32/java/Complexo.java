public class Complexo {
    protected double real;
    protected double imag;

    public Complexo(double real, double imag) {
        this.real = real;
        this.imag = imag;
    }

    public Complexo() {
        this(0.0, 0.0);
    }

    public double modulo() {
        // Retorna o módulo do número complexo.
        return Math.sqrt((real * real) + (imag * imag));
    }

    public double angulo() {
        // Retorna o ângulo do número complexo em graus 0 à 180.
        // Converte de rad para grau
        return Math.acos(real / modulo()) * 180.0 / Math.PI;
    }

    // Sets e gets
    public void setReal(double real) { this.real = real; }
    public void setImag(double imag) { this.imag = imag; }

    public double getReal() { return this.real; }
    public double getImag() { return this.imag; }
}
