from DAO import DAO
from Cliente import Cliente
class EntregadorDAO(DAO):
    def __init__(self): super().__init__("entregadores.json")
    def Listar_Email(self,email):
        return next((u for u in self._dados if u.get_email().casefold()==email.strip().casefold()),None)
    def _para_dict(self,u): return {"id":u.get_id(),"nome":u.get_nome(),"email":u.get_email(),"telefone":u.get_telefone(),"salt":u.get_salt(),"senha_hash":u.get_senha_hash()}
    def _de_dict(self,d): return Cliente.carregar(d["id"],d["nome"],d["email"],d["salt"],d["senha_hash"],d.get("telefone",""))
