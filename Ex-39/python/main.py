from Pessoa import Pessoa
from Aluno import Aluno


def main():
    joao = Pessoa("Joao", 20)

    joao.Mostradados()

    bruno = Aluno("Bruno", 19, "eng comp")

    # static_cast<Pessoa*>(&bruno)->Mostradados()
    # Cast de PONTEIRO mantem o polimorfismo: o metodo chamado e o da
    # classe real do objeto (Aluno), e nenhum objeto auxiliar e criado
    # ou destruido, preservando a contagem de pessoas.
    bruno.Mostradados()

    bruno.Mostradados()

    print(f"Foram criadas {Pessoa.QuantidadePessoas()} pessoas")


if __name__ == "__main__":
    main()
