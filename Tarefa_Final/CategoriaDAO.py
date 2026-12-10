
from DAO import DAO
from Categoria import Categoria


class CategoriaDAO(DAO):
    def __init__(self):
        super().__init__("categorias.json")

    def Listar_Descricao(self, descricao):
        for categoria in self._dados:
            if categoria.get_descricao().strip().lower() == descricao.strip().lower():
                return categoria
        return None

    def Atualizar(self, id, descricao):
        categoria = self.Listar_Id(id)

        if categoria is None:
            return False

        categoria.set_descricao(descricao)
        self.Salvar()
        return True

    def _para_dict(self, categoria):
        return {
            "id": categoria.get_id(),
            "descricao": categoria.get_descricao()
        }

    def _de_dict(self, dados):
        return Categoria(
            dados["id"],
            dados["descricao"]
        )
