class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def exibir(self):
        print(f"Olá {self.titular}, seu saldo é igual à {self.saldo}.")

    def depositar(self, valor):
        self.saldo += valor
    
    def sacar(self, valor):
        if self.saldo < 0:
            print("Saldo insuficiente!")
        else:
            self.saldo -= valor
            print(f"Operação realizada com sucesso!")

titular1 = ContaBancaria("Allana J. Mourão", 1000)
titular1.exibir()
titular1.depositar(650)
titular1.exibir()
titular1.sacar(500)
titular1.exibir()