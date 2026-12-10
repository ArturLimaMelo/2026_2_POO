from datetime import datetime

from Excecoes import RegraNegocioException


class Venda:
    def __init__(self, id, cliente, itens, data=None):
        self.__id = id
        self.__cliente = cliente
        self.__itens = itens
        self.__data = data or datetime.now()

        if isinstance(self.__data, str):
            self.__data = datetime.fromisoformat(self.__data)

        if self.__data > datetime.now():
            raise RegraNegocioException(
                "A data da venda não pode ser futura."
            )

    def get_id(self):
        return self.__id

    def get_cliente(self):
        return self.__cliente

    def get_itens(self):
        return self.__itens

    def get_data(self):
        return self.__data

    def get_total(self):
        return sum(item.get_subtotal() for item in self.__itens)