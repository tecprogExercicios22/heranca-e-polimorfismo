class Pessoa:
    # Atributos protegidos (_) para que Aluno e Professor derivem e os acessem.
    def __init__(self, nome: str = "Sem Nome", genero: str = 'm',
                 diaNasc: int = 1, mesNasc: int = 1, anoNasc: int = 1970):
        self._nome = nome
        self.setGenero(genero)
        self.setDataNascimento(diaNasc, mesNasc, anoNasc)

    def obter_descricao(self) -> str:
        descricao = ""

        # Nome
        descricao += self._nome + ", "

        # Genero
        if self._genero == 'f' or self._genero == 'F':
            descricao += "Mulher, "
        else:
            descricao += "Homem, "

        # Nascimento
        descricao += "nasceu em "
        descricao += f"{self._diaNasc}/{self._mesNasc}/{self._anoNasc}"

        return descricao

    def setDataNascimento(self, d: int, m: int, a: int):
        if d > 0 and d <= 31 and m > 0 and m <= 12:
            # Nao esta considerando ano bissexto
            if d <= 28:
                self._diaNasc = d
                self._mesNasc = m
                self._anoNasc = a
            else:
                if ((d > 28 and m == 2) or
                        (d > 30 and (m == 4 or m == 6 or m == 9 or m == 11))):
                    print("Dia invalido para este mes! Data inicializada com valor default")
                    self._diaNasc = 1
                    self._mesNasc = 1
                    self._anoNasc = 1970
                else:
                    self._diaNasc = d
                    self._mesNasc = m
                    self._anoNasc = a
        else:
            print("Data de nascimento invalida! Data inicializada com valor default")
            self._diaNasc = 1
            self._mesNasc = 1
            self._anoNasc = 1970

    def setGenero(self, g: str):
        if g == 'm' or g == 'M':
            self._genero = g
        elif g == 'f' or g == 'F':
            self._genero = g
        else:
            print(f"Genero {g} invalido! Nao foi setado!")
