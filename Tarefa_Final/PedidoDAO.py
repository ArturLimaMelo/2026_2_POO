
from DAO import DAO
from Pedido import Pedido


class PedidoDAO(DAO):
    def __init__(self):
        super().__init__("pedidos.json")

    def Listar_Cliente(self, id_cliente):
        return [
            pedido for pedido in self._dados
            if pedido.get_id_cliente() == id_cliente
        ]

    def _para_dict(self, pedido):
        return {
            "id": pedido.get_id(),
            "id_cliente": pedido.get_id_cliente(),
            "nome_cliente": pedido.get_nome_cliente(),
            "itens": pedido.get_itens(),
            "data": pedido.get_data(),
            "status": pedido.get_status()
        }

    def _de_dict(self, dados):
        return Pedido(
            dados["id"],
            dados["id_cliente"],
            dados["nome_cliente"],
            dados["itens"],
            dados["data"],
            dados["status"]
        )
