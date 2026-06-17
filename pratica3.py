class Produto:
    def __init__(self, nome, preco, emEstoque):
        self.nomeProduto = nome
        self.preco = preco
        self.estoque = emEstoque

    def exibir(self):
        print(f"Produto {self.nomeProduto} | valor:{self.preco} | quantidade em estoque:{self.estoque}")

    def adicionar_estoque(self, valor):
        print(f"Foi adicionado ao estoque {valor} {self.nomeProduto}(s).")
        self.estoque += valor
    
    def vender(self, valor):
        if self.estoque < valor:
            print("Estoque insuficiente!")
        else:
            self.estoque -= valor
            total = self.preco*valor
            print(f"Venda concluida. Valor da compra igual à {total}.")

Venda = Produto("Boneca",120.00, 50)
Venda.exibir()
Venda.adicionar_estoque(20)
Venda.exibir()
Venda.vender(5)
Venda.exibir()