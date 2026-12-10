from Excecoes import RegraNegocioException
class Produto:
    def __init__(self,id,descricao,preco,estoque,idCategoria,imagem=None):
        self.__id=id; self.set_descricao(descricao); self.set_preco(preco); self.set_estoque(estoque); self.__idCategoria=idCategoria; self.__imagem=imagem
    def get_id(self): return self.__id
    def set_id(self,id): self.__id=id
    def get_descricao(self): return self.__descricao
    def set_descricao(self,v):
        if not v or not v.strip(): raise RegraNegocioException("A descrição do produto não pode ficar vazia.")
        self.__descricao=v.strip()
    def get_preco(self): return self.__preco
    def set_preco(self,v):
        if v<0: raise RegraNegocioException("O preço do produto não pode ser negativo.")
        self.__preco=v
    def get_estoque(self): return self.__estoque
    def set_estoque(self,v):
        if v<0: raise RegraNegocioException("O estoque do produto não pode ser negativo.")
        self.__estoque=v
    def get_idCategoria(self): return self.__idCategoria
    def set_idCategoria(self,v): self.__idCategoria=v
    def get_imagem(self): return self.__imagem
    def set_imagem(self,v): self.__imagem=v
    def __str__(self): return f"ID: {self.__id} | Produto: {self.__descricao} | Preço: R$ {self.__preco:.2f} | Estoque: {self.__estoque} | Categoria: {self.__idCategoria}"
