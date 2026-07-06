public class CursoMestrado extends Curso {
    private float notaDefesa;

    public CursoMestrado(float notaDefesa, String nome, int cargaHorariaMin) {
        super(nome, cargaHorariaMin);
        this.notaDefesa = notaDefesa;
    }

    public CursoMestrado() {
        this(0, "Sem Nome", 0);
    }

    // Nao eh polimorfismo, pois a funcao da base nao eh virtual e os argumentos sao diferentes
    public boolean cumpriuCriterios(int cargaHorariaCumprida, float nota) {
        return cargaHorariaCumprida >= cargaHorariaMin && nota >= this.notaDefesa;
    }
}
