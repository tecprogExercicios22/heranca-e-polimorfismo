from Complexo import Complexo
from Real import Real


def imprimeTipoReal(r: Real):
    print(f"Valor = {r.getReal():g}", end="")
    print("\t sinal: ", end="")
    if r.sinal() == 1:
        print("Positivo")
    else:
        print("Negativo")


def imprimeTipoComplexo(c: Complexo):
    print(f"z = {c.getReal():g}", end="")

    # Imprime parte imaginaria
    if c.getImag() < 0:
        print(f" {c.getImag():g}i", end="")
    else:
        print(f" +{c.getImag():g}i", end="")

    # Angulo e modulo
    ang = c.angulo()
    # Replica o "-nan" impresso pelo cout do C++ quando o angulo e indefinido
    ang_str = "-nan" if ang != ang else f"{ang:g}"
    print(f"\t Angulo: {ang_str}", end="")
    print(f"\t |z| = {c.modulo():g}")


def main():
    v1 = Real(10.0)
    v2 = Real(-5.0)

    c1 = Complexo(0.0, 0.0)
    c2 = Complexo(1.0, 0.0)
    c3 = Complexo(3.0, 4.0)
    c4 = Complexo(0.0, 1.0)
    c5 = Complexo(-1.0, 1.0)
    c6 = Complexo(-1.0, 0.0)
    c7 = Complexo(-1.0, -1.0)
    c8 = Complexo(0.0, -1.0)
    c9 = Complexo(1.0, -1.0)

    imprimeTipoReal(v1)
    imprimeTipoReal(v2)

    imprimeTipoComplexo(c1)
    imprimeTipoComplexo(c2)
    imprimeTipoComplexo(c3)
    imprimeTipoComplexo(c4)
    imprimeTipoComplexo(c5)
    imprimeTipoComplexo(c6)
    imprimeTipoComplexo(c7)
    imprimeTipoComplexo(c8)
    imprimeTipoComplexo(c9)


if __name__ == "__main__":
    main()
