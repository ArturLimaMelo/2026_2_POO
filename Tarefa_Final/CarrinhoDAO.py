import json
import os


class CarrinhoDAO:

    def __init__(self):
        self.arquivo = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "carrinhos.json"
        )

    def Abrir(self):
        if not os.path.exists(self.arquivo):
            return {}

        try:
            with open(self.arquivo, "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)

        except (json.JSONDecodeError, TypeError):
            return {}

    def Salvar(self, dados):
        with open(self.arquivo, "w", encoding="utf-8") as arquivo:
            json.dump(
                dados,
                arquivo,
                ensure_ascii=False,
                indent=4
            )

    def Obter(self, id_cliente):
        dados = self.Abrir()

        carrinho = dados.get(str(id_cliente), {})

        return {
            int(produto_id): int(quantidade)
            for produto_id, quantidade in carrinho.items()
        }

    def Atualizar(self, id_cliente, carrinho):
        dados = self.Abrir()

        dados[str(id_cliente)] = {
            str(produto_id): quantidade
            for produto_id, quantidade in carrinho.items()
        }

        self.Salvar(dados)

    def Limpar(self, id_cliente):
        dados = self.Abrir()

        dados[str(id_cliente)] = {}

        self.Salvar(dados)