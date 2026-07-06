from Curso import Curso
from CursoMestrado import CursoMestrado


def main():
    cursoNormal = Curso("Nome do Curso", 60)
    cursoMestrado = CursoMestrado(7.0, "Nome do Mestrado", 40)

    # Teste curso normal
    if cursoNormal.cumpriuCriterios(90):
        print("Cumpriu o criterio do curso normal")
    else:
        print("Nao cumpriu o criterio do curso normal")

    # Teste curso mestrado
    if cursoMestrado.cumpriuCriterios(30, 8.0):
        print("Cumpriu os criterios do curso Mestrado")
    else:
        print("Nao cumpriu os criterios do curso Mestrado")


if __name__ == "__main__":
    main()
