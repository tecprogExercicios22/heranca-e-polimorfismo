from Pessoa import Pessoa
from Aluno import Aluno


def main():
    joao = Pessoa("Joao", 20)
    joao.Mostradados()

    bruno = Aluno("Bruno", 19, "eng comp")

    # mostrando que um aluno tbm e uma Pessoa e e possivel a conversao.
    # O static_cast<Pessoa>(bruno) faz "slicing": cria uma Pessoa e chama
    # Pessoa::Mostradados. Replicamos chamando o metodo da classe base.
    Pessoa.Mostradados(bruno)

    bruno.Mostradados()


if __name__ == "__main__":
    main()
