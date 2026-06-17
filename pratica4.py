class Aluno:
    def __init__(self, nomeAluno, Nota):
        self.nome = nomeAluno
        self.nota = Nota

    def mostrar_nota(self):
        print(f"Olá {self.nome}, sua nota de média nessa etapa é {self.nota}.")

    def verificar_aprovacao(self):
        if self.nota < 7:
            print("Situação:Aluno reprovado!")
        else:
            print(f"Situação:Aluno aprovado!!.")

Boletim1 = Aluno("Melissa F.", 6)
Boletim1.mostrar_nota()
Boletim1.verificar_aprovacao()
Boletim2 = Aluno("Julieta Mendes", 8)
Boletim2.mostrar_nota()
Boletim2.verificar_aprovacao()