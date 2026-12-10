import hashlib
import secrets
import hmac

from Excecoes import RegraNegocioException


class Cliente:
    def __init__(
        self, id, nome, email, telefone,
        senha=None, salt=None, senha_hash=None
    ):
        if not nome or not nome.strip():
            raise RegraNegocioException(
                "O nome do cliente não pode ficar vazio."
            )

        if not email or not email.strip():
            raise RegraNegocioException(
                "O e-mail do cliente não pode ficar vazio."
            )

        if senha_hash is None and (not senha or not senha.strip()):
            raise RegraNegocioException(
                "A senha do cliente não pode ficar vazia."
            )

        self.__id = id
        self.__nome = nome.strip()
        self.__email = email.strip()
        self.__telefone = telefone

        self.__salt = salt or secrets.token_hex(16)

        if senha_hash is not None:
            self.__senha_hash = senha_hash
        else:
            self.__senha_hash = self._gerar_hash(senha)

    def _gerar_hash(self, senha):
        return hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode("utf-8"),
            bytes.fromhex(self.__salt),
            100_000
        ).hex()

    def verificar_senha(self, senha):
        hash_tentativa = self._gerar_hash(senha)

        return hmac.compare_digest(
            self.__senha_hash,
            hash_tentativa
        )

    def get_senha_hash(self):
        return self.__senha_hash

    def get_salt(self):
        return self.__salt

    def get_id(self):
        return self.__id

    def set_id(self, id):
        self.__id = id

    def get_nome(self):
        return self.__nome

    def set_nome(self, nome):
        if not nome or not nome.strip():
            raise RegraNegocioException(
                "O nome do cliente não pode ficar vazio."
            )

        self.__nome = nome.strip()

    def get_email(self):
        return self.__email

    def set_email(self, email):
        if not email or not email.strip():
            raise RegraNegocioException(
                "O e-mail do cliente não pode ficar vazio."
            )

        self.__email = email.strip()

    def get_telefone(self):
        return self.__telefone

    def set_telefone(self, telefone):
        self.__telefone = telefone

    def __str__(self):
        return (
            f"ID: {self.__id} | Nome: {self.__nome} | "
            f"E-mail: {self.__email} | Telefone: {self.__telefone}"
        )
    @classmethod
    def carregar(cls, id, nome, email, salt, senha_hash, telefone=""):
        cliente = cls.__new__(cls)

        cliente._Cliente__id = id
        cliente._Cliente__nome = nome
        cliente._Cliente__email = email
        cliente._Cliente__telefone = telefone
        cliente._Cliente__salt = salt
        cliente._Cliente__senha_hash = senha_hash

        return cliente