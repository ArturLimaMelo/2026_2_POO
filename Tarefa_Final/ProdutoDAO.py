from DAO import DAO
from Produto import Produto
class ProdutoDAO(DAO):
    def __init__(self): super().__init__("produtos.json")
    def Listar_Descricao(self,descricao):
        for p in self._dados:
            if p.get_descricao().strip().lower()==descricao.strip().lower(): return p
        return None
    def Atualizar(self,id,descricao,preco,estoque,idCategoria,imagem=None):
        p=self.Listar_Id(id)
        if p is None: return False
        p.set_descricao(descricao); p.set_preco(preco); p.set_estoque(estoque); p.set_idCategoria(idCategoria)
        if imagem is not None: p.set_imagem(imagem)
        self.Salvar(); return True
    def _para_dict(self,p): return {"id":p.get_id(),"descricao":p.get_descricao(),"preco":p.get_preco(),"estoque":p.get_estoque(),"idCategoria":p.get_idCategoria(),"imagem":p.get_imagem()}
    def _de_dict(self,d): return Produto(d["id"],d["descricao"],d["preco"],d["estoque"],d["idCategoria"],d.get("imagem"))
