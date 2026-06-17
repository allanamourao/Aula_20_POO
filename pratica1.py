class Carro:
    def __init__(self, marcaDigitada, modeloDigitado, velocidadeDigitada):
        self.marca = marcaDigitada
        self.modelo = modeloDigitado
        self.velocidade = velocidadeDigitada

    def exibir(self):
        print(f"O carro {self.modelo} é da marca {self.marca} e está à velocidade de {self.velocidade} km/hr")

    def acelerar(self):
        self.velocidade += 10

    def frear(self):
        self.velocidade -= self.velocidade

carro1 = Carro("Chevrolet", "Onix", 50)
carro1.exibir()
carro1.acelerar()
carro1.exibir()

carro2 = Carro("Toyota", "Corolla", 150)
carro2.exibir()
carro2.frear()
carro2.exibir()