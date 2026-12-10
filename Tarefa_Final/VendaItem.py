from Excecoes import RegraNegocioException


class VendaItem:
    def __init__(self, produto, preco, quantidade):
        if preco < 0:
            raise RegraNegocioException(
                "O preço do item da venda não pode ser negativo."
            )

        if quantidade <= 0:
            raise RegraNegocioException(
                "A quantidade do item deve ser maior que zero."
            )

        self.__produto = produto
        self.__preco = preco
        self.__quantidade = quantidade

    def get_produto(self):
        return self.__produto

    def get_preco(self):
        return self.__preco

    def get_quantidade(self):
        return self.__quantidade

    def get_subtotal(self):
        return self.__preco * self.__quantidade