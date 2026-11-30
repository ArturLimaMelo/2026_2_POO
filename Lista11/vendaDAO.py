import json
from datetime import datetime

from Venda import Venda
from VendaItem import VendaItem


class VendaDAO:
    def __init__(self):
        self.__vendas = []
        self.__arquivo = "vendas.json"

    def Listar(self):
        return self.__vendas

    def Listar_Id(self, id):
        for venda in self.__vendas:
            if venda.get_id() == id:
                return venda
        return None

    def Listar_Cliente(self, cliente_id):
        return [
            venda for venda in self.__vendas
            if venda.get_cliente().get_id() == cliente_id
        ]

    def Inserir(self, venda):
        if self.Listar_Id(venda.get_id()) is not None:
            return False

        self.__vendas.append(venda)
        self.Salvar()
        return True

    def Salvar(self):
        dados = []

        for venda in self.__vendas:
            dados.append({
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
            })

        with open(self.__arquivo, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=4)

    def Abrir(self, cliente_dao, produto_dao):
        try:
            with open(self.__arquivo, "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

            for registro in dados:
                cliente = cliente_dao.Listar_Id(
                    registro["cliente_id"]
                )

                if cliente is None:
                    continue

                itens = []

                for registro_item in registro["itens"]:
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

                data = datetime.fromisoformat(registro["data"])

                venda = Venda(
                    registro["id"],
                    cliente,
                    itens,
                    data
                )

                self.__vendas.append(venda)

        except FileNotFoundError:
            self.__vendas = []