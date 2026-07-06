public class Curso {
    protected int cargaHorariaMin;
    protected String nome;

    public Curso(String nome, int cargaHorariaMin) {
        this.nome = nome;
        this.cargaHorariaMin = cargaHorariaMin;
    }

    public Curso() {
        this("Sem Nome", 0);
    }

    public boolean cumpriuCriterios(int cargaHorariaCumprida) {
        return cargaHorariaCumprida >= cargaHorariaMin;
    }

    public String getNome() {
        return nome;
    }
}
