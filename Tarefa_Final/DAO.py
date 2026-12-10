
import json
import os


class DAO:
    def __init__(self, arquivo):
        self._dados = []
        self._arquivo = arquivo

    def Listar(self):
        return self._dados

    def Listar_Id(self, id):
        for objeto in self._dados:
            if objeto.get_id() == id:
                return objeto
        return None

    def Inserir(self, objeto):
        if self.Listar_Id(objeto.get_id()) is not None:
            return False

        self._dados.append(objeto)
        self.Salvar()
        return True

    def Excluir(self, id):
        objeto = self.Listar_Id(id)

        if objeto is None:
            return False

        self._dados.remove(objeto)
        self.Salvar()
        return True

    def Salvar(self):
        dados = [self._para_dict(objeto) for objeto in self._dados]

        with open(self._arquivo, "w", encoding="utf-8") as arquivo:
            json.dump(
                dados,
                arquivo,
                ensure_ascii=False,
                indent=4
            )

    def Abrir(self, *args):
        if not os.path.exists(self._arquivo):
            self._dados = []
            return

        try:
            with open(self._arquivo, "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

            self._dados = []

            for registro in dados:
                objeto = self._de_dict(registro, *args)

                if objeto is not None:
                    self._dados.append(objeto)

        except (json.JSONDecodeError, KeyError, TypeError):
            print(f"Erro ao abrir {self._arquivo}.")

    def _para_dict(self, objeto):
        raise NotImplementedError

    def _de_dict(self, dados, *args):
        raise NotImplementedError
