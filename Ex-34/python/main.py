from Pessoa import Pessoa
from Aluno import Aluno
from Professor import Professor


def main():
    mulher = Pessoa("Ada Lovelace", 'f', 10, 12, 1815)
    homem = Pessoa()
    aluno = Aluno("Fulano", 'm', 31, 12, 2000, "Engenharia da Computacao", 2020)
    professor = Professor("Ciclana", 'F', 15, 6, 1990, "UTFPR", 2015)

    print("Mulher: " + mulher.obter_descricao())
    print("Homem: " + homem.obter_descricao())
    print("Aluno(a): " + aluno.obter_descricao())
    print("Professor(a): " + professor.obter_descricao())


if __name__ == "__main__":
    main()
