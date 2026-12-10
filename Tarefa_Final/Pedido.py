from datetime import datetime
class Pedido:
    STATUS=("Pedido realizado","Pedido enviado","Pedido entregue")
    def __init__(self,id,id_cliente,nome_cliente,itens,data=None,status="Pedido realizado",id_entregador=None,nome_entregador=None,avaliacao=None):
        self.__id=id; self.__id_cliente=id_cliente; self.__nome_cliente=nome_cliente; self.__itens=itens; self.__data=data or datetime.now().isoformat()
        self.__status=status if status in ("Confirmado","Pedido realizado","Pedido enviado","Pedido entregue") else "Pedido realizado"
        self.__id_entregador=id_entregador; self.__nome_entregador=nome_entregador; self.__avaliacao=avaliacao
    def get_id(self): return self.__id
    def get_id_cliente(self): return self.__id_cliente
    def get_nome_cliente(self): return self.__nome_cliente
    def get_itens(self): return self.__itens
    def get_data(self): return self.__data
    def get_status(self): return self.__status
    def set_status(self,status):
        if status not in self.STATUS: raise ValueError("Status inválido.")
        self.__status=status
    def get_id_entregador(self): return self.__id_entregador
    def get_nome_entregador(self): return self.__nome_entregador
    def atribuir_entregador(self,id,nome): self.__id_entregador=id; self.__nome_entregador=nome
    def get_avaliacao(self): return self.__avaliacao
    def set_avaliacao(self,avaliacao): self.__avaliacao=avaliacao
    def get_total(self): return sum(i["preco"]*i["quantidade"] for i in self.__itens)
    def __str__(self): return f"Pedido: {self.__id} | Cliente: {self.__nome_cliente} | Total: R$ {self.get_total():.2f} | Status: {self.__status}"
