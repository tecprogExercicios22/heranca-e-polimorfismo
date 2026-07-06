public class Professor extends Pessoa {
    private String universidade;
    private int anoIngresso;

    public Professor(String nome, char genero, int diaNasc, int mesNasc, int anoNasc, String universidade, int anoIngresso) {
        super(nome, genero, diaNasc, mesNasc, anoNasc);
        this.universidade = universidade;
        this.anoIngresso = anoIngresso;
    }

    public Professor(String nome, char genero, int diaNasc, int mesNasc, int anoNasc) {
        this(nome, genero, diaNasc, mesNasc, anoNasc, "Sem Universidade", 2000);
    }

    @Override
    public String obter_descricao() {
        String descricao = "";

        // Nome
        descricao += nome + ", ";

        // Genero
        if (genero == 'f' || genero == 'F')
            descricao += "Mulher, ";
        else
            descricao += "Homem, ";

        // Nascimento
        descricao += "nasceu em ";
        descricao += diaNasc + "/" + mesNasc + "/" + anoNasc;

        descricao += ", professor da " + universidade + " desde " + anoIngresso;

        return descricao;
    }
}
