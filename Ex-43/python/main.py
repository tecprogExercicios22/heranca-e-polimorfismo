from ConstrutorExpressao import ConstrutorExpressao, limparExpressao


def exemplo1():
    expr = None
    soma = None
    divisaoPorZero = None

    print("=== Exemplo 1 ===")

    try:
        # Criando a expressao: (5 + 3) * (10 / 2) - 4^2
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
        )

        print(f"Expressao: {expr.toString()}")
        print(f"Resultado: {expr.calcular():g}")
        print()

        # Testando expressoes mais simples
        soma = ConstrutorExpressao.soma(
            ConstrutorExpressao.operando(15),
            ConstrutorExpressao.operando(25)
        )

        print(f"Expressao: {soma.toString()}")
        print(f"Resultado: {soma.calcular():g}")
        print()

        # Testando divisao por zero (deve lancar excecao)
        print("Testando divisao por zero:")
        divisaoPorZero = ConstrutorExpressao.divisao(
            ConstrutorExpressao.operando(10),
            ConstrutorExpressao.operando(0)
        )

        print(f"Expressao: {divisaoPorZero.toString()}")
        # No C++ "Resultado: " eh impresso (cout <<) antes de calcular()
        # lancar a excecao, ficando na mesma linha que a mensagem de erro.
        print("Resultado: ", end="")
        print(f"{divisaoPorZero.calcular():g}")

    except Exception as e:
        print(f"Erro: {e}")

    # Limpeza da memoria
    limparExpressao(expr)
    limparExpressao(soma)
    limparExpressao(divisaoPorZero)


def exemplo2():
    print("=== Exemplo 2 ===")

    # Criando operandos individuais
    num1 = ConstrutorExpressao.operando(7.5)
    num2 = ConstrutorExpressao.operando(2.5)
    num3 = ConstrutorExpressao.operando(3.0)

    # Criando operacoes
    multiplicacao = ConstrutorExpressao.multiplicacao(num1, num2)
    soma = ConstrutorExpressao.soma(multiplicacao, num3)

    print(f"Operacao: {soma.toString()}")
    print(f"Resultado: {soma.calcular():g}")
    print()

    # Testando clonagem
    copia = soma.clone()
    print(f"Copia da expressao: {copia.toString()}")
    print(f"Resultado da copia: {copia.calcular():g}")
    print()

    # Limpeza da memoria
    limparExpressao(soma)
    limparExpressao(copia)


def main():
    print("=== Hierarquia de Classes para Expressoes Numericas ===")
    print()

    exemplo1()
    print()
    exemplo2()


if __name__ == "__main__":
    main()
