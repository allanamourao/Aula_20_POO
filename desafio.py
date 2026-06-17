class Celular:
    def __init__(self, marcaDigitada, modeloDigitado, bateriaDigitada):
        self.marca = marcaDigitada
        self.modelo = modeloDigitado
        self.bateria = bateriaDigitada

    def exibir(self):
         if self.bateria <= 100 and self.bateria >= 0:
            print(f"A bateria do aparelho {self.modelo} está em {self.bateria}%.")

    def ligar(self):
        if self.bateria <= 100 and self.bateria >= 0:
            print("\n Atenção:Ao ligar o aparelho vc perdeu carga.")
            self.bateria -= 10
        else:
            print("BATERIA INVÁLIDA")

    def carregar(self):
        if self.bateria <= 100 and self.bateria >= 0:
         print("\n Celular carregando.")
         self.bateria += 10
        else:
            print("BATERIA INVÁLIDA")

A56 = Celular("Samsung", "A56", -1)
A56.exibir()
A56.ligar()
A56.exibir()
A56.carregar()
A56.exibir()