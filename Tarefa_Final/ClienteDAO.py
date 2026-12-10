
from DAO import DAO
from Cliente import Cliente


class ClienteDAO(DAO):
    def __init__(self):
        super().__init__("clientes.json")

    def Listar_Email(self, email):
        for cliente in self._dados:
            if cliente.get_email().strip().lower() == email.strip().lower():
                return cliente
        return None

    def Inserir(self, cliente):
        if self.Listar_Id(cliente.get_id()) is not None:
            return False

        if self.Listar_Email(cliente.get_email()) is not None:
            return False

        return super().Inserir(cliente)

    def Atualizar(self, id, nome, email, telefone):
        cliente = self.Listar_Id(id)

        if cliente is None:
            return False

        outro = self.Listar_Email(email)

        if outro is not None and outro.get_id() != id:
            return False

        cliente.set_nome(nome)
        cliente.set_email(email)
        cliente.set_telefone(telefone)

        self.Salvar()
        return True

    def _para_dict(self, cliente):
        return {
            "id": cliente.get_id(),
            "nome": cliente.get_nome(),
            "email": cliente.get_email(),
            "telefone": cliente.get_telefone(),
            "salt": cliente.get_salt(),
            "senha_hash": cliente.get_senha_hash()
        }

    def _de_dict(self, dados):
        return Cliente.carregar(
            dados["id"],
            dados["nome"],
            dados["email"],
            dados["salt"],
            dados["senha_hash"],
            dados.get("telefone", "")
        )
