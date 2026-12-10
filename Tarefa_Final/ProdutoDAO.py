
from DAO import DAO
from Produto import Produto


class ProdutoDAO(DAO):
    def __init__(self):
        super().__init__("produtos.json")

    def Listar_Descricao(self, descricao):
        for produto in self._dados:
            if produto.get_descricao().strip().lower() == descricao.strip().lower():
                return produto
        return None

    def Atualizar(self, id, descricao, preco, estoque, idCategoria):
        produto = self.Listar_Id(id)

        if produto is None:
            return False

        produto.set_descricao(descricao)
        produto.set_preco(preco)
        produto.set_estoque(estoque)
        produto.set_idCategoria(idCategoria)

        self.Salvar()
        return True

    def _para_dict(self, produto):
        return {
            "id": produto.get_id(),
            "descricao": produto.get_descricao(),
            "preco": produto.get_preco(),
            "estoque": produto.get_estoque(),
            "idCategoria": produto.get_idCategoria()
        }

    def _de_dict(self, dados):
        return Produto(
            dados["id"],
            dados["descricao"],
            dados["preco"],
            dados["estoque"],
            dados["idCategoria"]
        )
