import json
from pathlib import Path


class AvaliacaoDAO:

    def __init__(self):
        self.arquivo = Path(__file__).resolve().parent / "avaliacoes.json"
        self.dados = []

    def Abrir(self):
        if not self.arquivo.exists():
            self.dados = []
            return

        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                self.dados = json.load(f)

        except (json.JSONDecodeError, OSError):
            self.dados = []

    def Salvar(self):
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(
                self.dados,
                f,
                ensure_ascii=False,
                indent=4
            )

    def Listar(self):
        return self.dados

    def Inserir(self, avaliacao):
        self.dados.append(avaliacao)
        self.Salvar()
        return True

    def Listar_Produto(self, id_produto):
        return [
            a for a in self.dados
            if a["id_produto"] == id_produto
        ]

    def Listar_Cliente_Produto(self, id_cliente, id_produto):
        return next(
            (
                a for a in self.dados
                if a["id_cliente"] == id_cliente
                and a["id_produto"] == id_produto
            ),
            None
        )