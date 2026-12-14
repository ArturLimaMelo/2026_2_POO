from Cliente import Cliente
from EntregadorDAO import EntregadorDAO
from Categoria import Categoria
from Produto import Produto

from ClienteDAO import ClienteDAO
from CategoriaDAO import CategoriaDAO
from ProdutoDAO import ProdutoDAO
from PedidoDAO import PedidoDAO
from vendaDAO import VendaDAO
from AvaliacaoDAO import AvaliacaoDAO

from CarrinhoService import CarrinhoService
from Excecoes import RegraNegocioException


class Service:

    def __init__(self):
        self.cliente_dao = ClienteDAO()
        self.categoria_dao = CategoriaDAO()
        self.produto_dao = ProdutoDAO()
        self.pedido_dao = PedidoDAO()
        self.venda_dao = VendaDAO()
        self.entregador_dao = EntregadorDAO()

        self.cliente_dao.Abrir()
        self.entregador_dao.Abrir()
        self.categoria_dao.Abrir()
        self.produto_dao.Abrir()
        self.pedido_dao.Abrir()
        
        self.venda_dao.Abrir(
            self.cliente_dao,
            self.produto_dao
        )

        self.avaliacao_dao = AvaliacaoDAO()
        self.avaliacao_dao.Abrir()
        self._criar_admin()

 
    @staticmethod
    def _proximo_id(lista):
        if not lista:
            return 1

        return max(obj.get_id() for obj in lista) + 1

    @staticmethod
    def _normalizar(texto):
        return texto.strip().casefold()

    def _criar_admin(self):
        admin = self.cliente_dao.Listar_Email("admin")

        if admin is None:
            id = self._proximo_id(self.cliente_dao.Listar())

            administrador = Cliente(
                id,
                "Administrador",
                "admin",
                "",
                "admin123"
            )

            self.cliente_dao.Inserir(administrador)

  
    def cliente_inserir(self, nome, email, fone, senha):
        if self.cliente_dao.Listar_Email(email.strip()) is not None:
            raise RegraNegocioException(
                "Já existe um cliente cadastrado com esse e-mail."
            )

        id = self._proximo_id(self.cliente_dao.Listar())

        cliente = Cliente(
            id,
            nome,
            email,
            fone,
            senha
        )

        if not self.cliente_dao.Inserir(cliente):
            raise RegraNegocioException(
                "Não foi possível cadastrar o cliente."
            )

        return True

    def cliente_listar(self):
        return self.cliente_dao.Listar()

    def cliente_listar_id(self, id):
        return self.cliente_dao.Listar_Id(id)

    def cliente_atualizar(self, id, nome, email, fone):
        cliente = self.cliente_dao.Listar_Id(id)

        if cliente is None:
            raise RegraNegocioException(
                "Cliente não encontrado."
            )

        outro = self.cliente_dao.Listar_Email(email.strip())

        if outro is not None and outro.get_id() != id:
            raise RegraNegocioException(
                "Já existe outro cliente cadastrado com esse e-mail."
            )

        cliente.set_nome(nome)
        cliente.set_email(email)
        cliente.set_telefone(fone)

        self.cliente_dao.Salvar()
        return True

    def cliente_excluir(self, id):
        cliente = self.cliente_dao.Listar_Id(id)

        if cliente is None:
            raise RegraNegocioException(
                "Cliente não encontrado."
            )

        if self.pedido_dao.Listar_Cliente(id):
            raise RegraNegocioException(
                "Não é possível excluir um cliente que possui pedidos."
            )

        self.cliente_dao.Excluir(id)
        return True

   
    def categoria_inserir(self, descricao):
        if self.categoria_dao.Listar_Descricao(descricao) is not None:
            raise RegraNegocioException(
                "Já existe uma categoria com essa descrição."
            )

        id = self._proximo_id(self.categoria_dao.Listar())

        categoria = Categoria(id, descricao)

        if not self.categoria_dao.Inserir(categoria):
            raise RegraNegocioException(
                "Não foi possível cadastrar a categoria."
            )

        return True

    def categoria_listar(self):
        return self.categoria_dao.Listar()

    def categoria_listar_id(self, id):
        return self.categoria_dao.Listar_Id(id)

    def categoria_atualizar(self, id, descricao):
        categoria = self.categoria_dao.Listar_Id(id)

        if categoria is None:
            raise RegraNegocioException(
                "Categoria não encontrada."
            )

        outra = self.categoria_dao.Listar_Descricao(descricao)

        if outra is not None and outra.get_id() != id:
            raise RegraNegocioException(
                "Já existe outra categoria com essa descrição."
            )

        categoria.set_descricao(descricao)

        self.categoria_dao.Salvar()
        return True

    def categoria_excluir(self, id):
        categoria = self.categoria_dao.Listar_Id(id)

        if categoria is None:
            raise RegraNegocioException(
                "Categoria não encontrada."
            )

        for produto in self.produto_dao.Listar():
            if produto.get_idCategoria() == id:
                raise RegraNegocioException(
                    "Não é possível excluir uma categoria que possui produtos."
                )

        if not self.categoria_dao.Excluir(id):
            raise RegraNegocioException(
                "Não foi possível excluir a categoria."
            )

        return True

  
    def produto_inserir(self, descricao, preco, estoque, idCategoria, imagem=None):
        if self.produto_dao.Listar_Descricao(descricao) is not None:
            raise RegraNegocioException(
                "Já existe um produto com essa descrição."
            )

        if self.categoria_listar_id(idCategoria) is None:
            raise RegraNegocioException(
                "A categoria informada não existe."
            )

        id = self._proximo_id(self.produto_dao.Listar())

        produto = Produto(
            id,
            descricao,
            preco,
            estoque,
            idCategoria,
            imagem
        )

        if not self.produto_dao.Inserir(produto):
            raise RegraNegocioException(
                "Não foi possível cadastrar o produto."
            )

        return True

    def produto_listar(self):
        return self.produto_dao.Listar()

    def produto_listar_id(self, id):
        return self.produto_dao.Listar_Id(id)

    def produto_atualizar(self, id, descricao, preco, estoque, idCategoria, imagem=None):
        produto = self.produto_dao.Listar_Id(id)

        if produto is None:
            raise RegraNegocioException(
                "Produto não encontrado."
            )

        outro = self.produto_dao.Listar_Descricao(descricao)

        if outro is not None and outro.get_id() != id:
            raise RegraNegocioException(
                "Já existe outro produto com essa descrição."
            )

        if self.categoria_listar_id(idCategoria) is None:
            raise RegraNegocioException(
                "A categoria informada não existe."
            )

        produto.set_descricao(descricao)
        produto.set_preco(preco)
        produto.set_estoque(estoque)
        produto.set_idCategoria(idCategoria)
        if imagem is not None:
            produto.set_imagem(imagem)

        self.produto_dao.Salvar()
        return True

    def produto_excluir(self, id):
        produto = self.produto_dao.Listar_Id(id)

        if produto is None:
            raise RegraNegocioException(
                "Produto não encontrado."
            )

        if CarrinhoService.contem_produto(id):
            raise RegraNegocioException(
                "Não é possível excluir um produto que está no carrinho."
            )

        for pedido in self.pedido_dao.Listar():
            for item in pedido.get_itens():
                if item["produto_id"] == id:
                    raise RegraNegocioException(
                        "Não é possível excluir um produto que já foi vendido."
                    )

        self.produto_dao.Excluir(id)
        return True

    def produto_reajustar(self, percentual):
        if percentual == 0:
            raise RegraNegocioException(
                "O percentual de reajuste não pode ser zero."
            )

        if percentual <= -100:
            raise RegraNegocioException(
                "O percentual não pode ser igual ou inferior a -100%."
            )

        for produto in self.produto_dao.Listar():
            novo_preco = round(
                produto.get_preco() * (1 + percentual / 100),
                2
            )

            produto.set_preco(novo_preco)

        self.produto_dao.Salvar()
        return True

 
    def autenticar(self, email, senha):
        cliente = self.cliente_dao.Listar_Email(email.strip())
        if cliente is None:
            cliente = self.entregador_dao.Listar_Email(email.strip())

        if cliente is None:
            return None

        if not cliente.verificar_senha(senha):
            return None

        return cliente

  
    def cadastrar_cliente(self, nome, email, telefone, senha):
        if not nome.strip() or not email.strip():
            raise RegraNegocioException(
                "Nome e e-mail são obrigatórios."
            )

        if not telefone.strip() or not senha:
            raise RegraNegocioException(
                "Telefone e senha são obrigatórios."
            )

        return self.cliente_inserir(
            nome.strip(),
            email.strip(),
            telefone.strip(),
            senha
        )

   
    def pedido_listar(self):
        return self.pedido_dao.Listar()

    def pedido_listar_id(self, id):
        return self.pedido_dao.Listar_Id(id)

    def pedido_listar_cliente(self, id_cliente):
        return self.pedido_dao.Listar_Cliente(id_cliente)

    def pedido_inserir(self, pedido):
        return self.pedido_dao.Inserir(pedido)

   
    def venda_listar(self):
        return self.venda_dao.Listar()

    def venda_listar_id(self, id):
        return self.venda_dao.Listar_Id(id)

    def venda_listar_cliente(self, id_cliente):
        return self.venda_dao.Listar_Cliente(id_cliente)

    def pedido_confirmar_compra(self, cliente, itens):
        if not itens:
            raise RegraNegocioException(
                "Não é possível realizar uma compra sem produtos."
            )

        produtos = {}

        # Valida todos os produtos e quantidades.
        for item in itens:
            produto_id = item["produto_id"]
            produto = self.produto_dao.Listar_Id(produto_id)

            if produto is None:
                raise RegraNegocioException(
                    "Um dos produtos não existe mais."
                )

            if produto_id not in produtos:
                produtos[produto_id] = {
                    "produto": produto,
                    "quantidade": 0
                }

            produtos[produto_id]["quantidade"] += item["quantidade"]

        # Confere o estoque considerando possíveis produtos repetidos.
        for dados in produtos.values():
            produto = dados["produto"]

            if produto.get_estoque() < dados["quantidade"]:
                raise RegraNegocioException(
                    f"Estoque insuficiente para {produto.get_descricao()}."
                )

        pedidos = self.pedido_dao.Listar()
        pedido_id = self._proximo_id(pedidos)

        from Pedido import Pedido

        pedido = Pedido(
            pedido_id,
            cliente.get_id(),
            cliente.get_nome(),
            itens
        )

        # Guarda os estoques anteriores.
        estoques_anteriores = {
            produto_id: dados["produto"].get_estoque()
            for produto_id, dados in produtos.items()
        }

        try:
            # Atualiza o estoque.
            for dados in produtos.values():
                produto = dados["produto"]

                produto.set_estoque(
                    produto.get_estoque() - dados["quantidade"]
                )

            self.produto_dao.Salvar()

            # Registra o pedido.
            if not self.pedido_dao.Inserir(pedido):
                raise RegraNegocioException(
                    "Não foi possível registrar o pedido."
                )

        except Exception:
            # Restaura os estoques em caso de falha.
            for produto_id, estoque in estoques_anteriores.items():
                produto = self.produto_dao.Listar_Id(produto_id)

                if produto is not None:
                    produto.set_estoque(estoque)

            self.produto_dao.Salvar()

            if pedido in self.pedido_dao.Listar():
                self.pedido_dao.Listar().remove(pedido)
                self.pedido_dao.Salvar()

            raise

        return pedido

    def cadastrar_entregador(self,nome,email,telefone,senha):
        if not nome.strip() or not email.strip() or not telefone.strip() or not senha: raise RegraNegocioException("Preencha todos os campos.")
        if self.cliente_dao.Listar_Email(email.strip()) or self.entregador_dao.Listar_Email(email.strip()): raise RegraNegocioException("Já existe uma conta com esse e-mail.")
        u=Cliente(self._proximo_id(self.entregador_dao.Listar()),nome,email,telefone,senha)
        if not self.entregador_dao.Inserir(u): raise RegraNegocioException("Não foi possível cadastrar o entregador.")
        return True
    def entregador_listar(self): return self.entregador_dao.Listar()
    def entregador_excluir(self,id):
        if self.pedido_dao.Listar_Entregador(id): raise RegraNegocioException("O entregador possui pedidos atribuídos.")
        if not self.entregador_dao.Excluir(id): raise RegraNegocioException("Entregador não encontrado.")
        return True
    def pedido_listar_entregador(self,id): return self.pedido_dao.Listar_Entregador(id)
    def pedido_atribuir_entregador(self,id_pedido,id_entregador):
        p=self.pedido_dao.Listar_Id(id_pedido)
        if p is None: raise RegraNegocioException("Pedido não encontrado.")
        if id_entregador is None: p.atribuir_entregador(None,None)
        else:
            u=self.entregador_dao.Listar_Id(id_entregador)
            if u is None: raise RegraNegocioException("Entregador não encontrado.")
            p.atribuir_entregador(u.get_id(),u.get_nome())
        self.pedido_dao.Salvar(); return True
    def pedido_atualizar_status(self,id_pedido,status,id_entregador=None):
        p=self.pedido_dao.Listar_Id(id_pedido)
        if p is None: raise RegraNegocioException("Pedido não encontrado.")
        if status=="Pedido entregue" and id_entregador is not None and p.get_id_entregador()!=id_entregador: raise RegraNegocioException("Pedido não atribuído a você.")
        try: p.set_status(status)
        except ValueError as e: raise RegraNegocioException(str(e))
        self.pedido_dao.Salvar(); return True
    def pedido_avaliar(self,id_pedido,id_cliente,nota,comentario):
        p=self.pedido_dao.Listar_Id(id_pedido)
        if p is None or p.get_id_cliente()!=id_cliente: raise RegraNegocioException("Pedido não encontrado.")
        if p.get_status()!="Pedido entregue": raise RegraNegocioException("Só é possível avaliar pedidos entregues.")
        if p.get_avaliacao() is not None: raise RegraNegocioException("Pedido já avaliado.")
        if not 1<=int(nota)<=5: raise RegraNegocioException("Nota inválida.")
        p.set_avaliacao({"nota":int(nota),"comentario":comentario.strip()}); self.pedido_dao.Salvar(); return True

    def usuario_atualizar_perfil(self, usuario, perfil, nome, email, telefone):
        if perfil == "entregador":
            atual = self.entregador_dao.Listar_Id(usuario.get_id())
            dao = self.entregador_dao
            outro_cliente = self.cliente_dao.Listar_Email(email.strip())
        else:
            atual = self.cliente_dao.Listar_Id(usuario.get_id())
            dao = self.cliente_dao
            outro_cliente = self.entregador_dao.Listar_Email(email.strip())
        if atual is None: raise RegraNegocioException("Usuário não encontrado.")
        outro = dao.Listar_Email(email.strip())
        if (outro is not None and outro.get_id()!=usuario.get_id()) or outro_cliente is not None:
            raise RegraNegocioException("Já existe outra conta com esse e-mail.")
        atual.set_nome(nome); atual.set_email(email); atual.set_telefone(telefone)
        dao.Salvar()
        return True

    def produto_avaliar(self, id_cliente, id_produto, nota, comentario=""):

        produto = self.produto_listar_id(id_produto)

        if produto is None:
            raise RegraNegocioException("Produto não encontrado.")

        if not 1 <= int(nota) <= 5:
            raise RegraNegocioException("A nota deve ser entre 1 e 5.")

        existente = self.avaliacao_dao.Listar_Cliente_Produto(
            id_cliente,
            id_produto
        )

        if existente is not None:
            raise RegraNegocioException(
                "Você já avaliou este produto."
            )

        pedidos = self.pedido_listar_cliente(id_cliente)

        comprou = any(
            pedido.get_status() == "Pedido entregue"
            and any(
                item["produto_id"] == id_produto
                for item in pedido.get_itens()
            )
            for pedido in pedidos
        )

        if not comprou:
            raise RegraNegocioException(
                "Você só pode avaliar produtos de pedidos entregues."
            )

        avaliacao = {
            "id_cliente": id_cliente,
            "id_produto": id_produto,
            "nota": int(nota),
            "comentario": comentario.strip()
        }

        self.avaliacao_dao.Inserir(avaliacao)

        return True


    def produto_listar_avaliacoes(self, id_produto):
        return self.avaliacao_dao.Listar_Produto(id_produto)


    def produto_calcular_media(self, id_produto):
        avaliacoes = self.produto_listar_avaliacoes(id_produto)

        if not avaliacoes:
            return 0

        return sum(a["nota"] for a in avaliacoes) / len(avaliacoes)


    def produto_quantidade_avaliacoes(self, id_produto):
        return len(self.produto_listar_avaliacoes(id_produto))