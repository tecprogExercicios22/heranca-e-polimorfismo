public class ConstrutorExpressao {

    public static Expressao operando(double valor) {
        return new Operando(valor);
    }

    public static Expressao soma(Expressao esq, Expressao dir) {
        return new Soma(esq, dir);
    }

    public static Expressao subtracao(Expressao esq, Expressao dir) {
        return new Subtracao(esq, dir);
    }

    public static Expressao multiplicacao(Expressao esq, Expressao dir) {
        return new Multiplicacao(esq, dir);
    }

    public static Expressao divisao(Expressao esq, Expressao dir) {
        return new Divisao(esq, dir);
    }

    public static Expressao potencia(Expressao base, Expressao expoente) {
        return new Potencia(base, expoente);
    }
}
