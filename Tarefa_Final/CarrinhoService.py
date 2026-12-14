from CarrinhoDAO import CarrinhoDAO


class CarrinhoService:

    dao = CarrinhoDAO()

    @staticmethod
    def obter_carrinho(id_cliente):
        return CarrinhoService.dao.Obter(id_cliente)

    @staticmethod
    def adicionar(id_cliente, produto_id, quantidade=1):
        carrinho = CarrinhoService.obter_carrinho(id_cliente)

        carrinho[produto_id] = (
            carrinho.get(produto_id, 0) + quantidade
        )

        CarrinhoService.dao.Atualizar(id_cliente, carrinho)

    @staticmethod
    def remover(id_cliente, produto_id):
        carrinho = CarrinhoService.obter_carrinho(id_cliente)

        if produto_id in carrinho:
            del carrinho[produto_id]

        CarrinhoService.dao.Atualizar(id_cliente, carrinho)

    @staticmethod
    def alterar_quantidade(id_cliente, produto_id, quantidade):
        carrinho = CarrinhoService.obter_carrinho(id_cliente)

        if quantidade <= 0:
            CarrinhoService.remover(id_cliente, produto_id)

        elif produto_id in carrinho:
            carrinho[produto_id] = quantidade
            CarrinhoService.dao.Atualizar(id_cliente, carrinho)

    @staticmethod
    def limpar(id_cliente):
        CarrinhoService.dao.Limpar(id_cliente)

    @staticmethod
    def quantidade_itens(id_cliente):
        carrinho = CarrinhoService.obter_carrinho(id_cliente)
        return sum(carrinho.values())

    @staticmethod
    def contem_produto(id_cliente, produto_id):
        carrinho = CarrinhoService.obter_carrinho(id_cliente)
        return produto_id in carrinho