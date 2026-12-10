from DAO import DAO
from Pedido import Pedido
class PedidoDAO(DAO):
    def __init__(self): super().__init__("pedidos.json")
    def Listar_Cliente(self,id_cliente): return [p for p in self._dados if p.get_id_cliente()==id_cliente]
    def Listar_Entregador(self,id_entregador): return [p for p in self._dados if p.get_id_entregador()==id_entregador]
    def _para_dict(self,p): return {"id":p.get_id(),"id_cliente":p.get_id_cliente(),"nome_cliente":p.get_nome_cliente(),"itens":p.get_itens(),"data":p.get_data(),"status":p.get_status(),"id_entregador":p.get_id_entregador(),"nome_entregador":p.get_nome_entregador(),"avaliacao":p.get_avaliacao()}
    def _de_dict(self,d): return Pedido(d["id"],d["id_cliente"],d["nome_cliente"],d["itens"],d.get("data"),d.get("status","Pedido realizado"),d.get("id_entregador"),d.get("nome_entregador"),d.get("avaliacao"))
