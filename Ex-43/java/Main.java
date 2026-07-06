public class Main {

    private static void exemplo1() {
        Expressao expr = null;
        Expressao soma = null;
        Expressao divisaoPorZero = null;

        System.out.println("=== Exemplo 1 ===");

        try {
            // Criando a expressao: (5 + 3) * (10 / 2) - 4^2
            expr = ConstrutorExpressao.subtracao(
                ConstrutorExpressao.multiplicacao(
                    ConstrutorExpressao.soma(
                        ConstrutorExpressao.operando(5),
                        ConstrutorExpressao.operando(3)
                    ),
                    ConstrutorExpressao.divisao(
                        ConstrutorExpressao.operando(10),
                        ConstrutorExpressao.operando(2)
                    )
                ),
                ConstrutorExpressao.potencia(
                    ConstrutorExpressao.operando(4),
                    ConstrutorExpressao.operando(2)
                )
            );

            System.out.println("Expressao: " + expr.toString());
            System.out.println("Resultado: " + expr.calcular());
            System.out.println();

            // Testando expressoes mais simples
            soma = ConstrutorExpressao.soma(
                ConstrutorExpressao.operando(15),
                ConstrutorExpressao.operando(25)
            );

            System.out.println("Expressao: " + soma.toString());
            System.out.println("Resultado: " + soma.calcular());
            System.out.println();

            // Testando divisao por zero (deve lancar excecao)
            System.out.println("Testando divisao por zero:");
            divisaoPorZero = ConstrutorExpressao.divisao(
                ConstrutorExpressao.operando(10),
                ConstrutorExpressao.operando(0)
            );

            System.out.println("Expressao: " + divisaoPorZero.toString());
            System.out.println("Resultado: " + divisaoPorZero.calcular());

        } catch (Exception e) {
            System.out.println("Erro: " + e.getMessage());
        }
    }

    private static void exemplo2() {
        System.out.println("=== Exemplo 2 ===");

        // Criando operandos individuais
        Expressao num1 = ConstrutorExpressao.operando(7.5);
        Expressao num2 = ConstrutorExpressao.operando(2.5);
        Expressao num3 = ConstrutorExpressao.operando(3.0);

        // Criando operacoes
        Expressao multiplicacao = ConstrutorExpressao.multiplicacao(num1, num2);
        Expressao soma = ConstrutorExpressao.soma(multiplicacao, num3);

        System.out.println("Operacao: " + soma.toString());
        System.out.println("Resultado: " + soma.calcular());
        System.out.println();

        // Testando clonagem
        Expressao copia = soma.clone();
        System.out.println("Copia da expressao: " + copia.toString());
        System.out.println("Resultado da copia: " + copia.calcular());
        System.out.println();
    }

    public static void main(String[] args) {
        System.out.println("=== Hierarquia de Classes para Expressoes Numericas ===");
        System.out.println();

        exemplo1();
        System.out.println();
        exemplo2();
    }
}
