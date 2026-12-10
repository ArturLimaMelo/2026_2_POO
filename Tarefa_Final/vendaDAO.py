
from DAO import DAO
from Venda import Venda
from VendaItem import VendaItem
from datetime import datetime


class VendaDAO(DAO):
    def __init__(self):
        super().__init__("vendas.json")

    def Listar_Cliente(self, cliente_id):
        return [
            venda for venda in self._dados
            if venda.get_cliente().get_id() == cliente_id
        ]

    def _para_dict(self, venda):
        return {
            "id": venda.get_id(),
            "cliente_id": venda.get_cliente().get_id(),
            "data": venda.get_data().isoformat(),
            "itens": [
                {
                    "produto_id": item.get_produto().get_id(),
                    "preco": item.get_preco(),
                    "quantidade": item.get_quantidade()
                }
                for item in venda.get_itens()
            ]
        }

    def _de_dict(self, dados, cliente_dao, produto_dao):
        cliente = cliente_dao.Listar_Id(dados["cliente_id"])

        if cliente is None:
            return None

        itens = []

        for registro_item in dados["itens"]:
            produto = produto_dao.Listar_Id(
                registro_item["produto_id"]
            )

            if produto is None:
                continue

            itens.append(
                VendaItem(
                    produto,
                    registro_item["preco"],
                    registro_item["quantidade"]
                )
            )

        data = datetime.fromisoformat(dados["data"])

        return Venda(
            dados["id"],
            cliente,
            itens,
            data
        )

    def Abrir(self, cliente_dao, produto_dao):
        super().Abrir(cliente_dao, produto_dao)

        # Remove vendas cujo cliente não foi encontrado.
        self._dados = [
            venda for venda in self._dados
            if venda is not None
        ]
