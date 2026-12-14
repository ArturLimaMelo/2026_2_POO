from CarrinhoService import CarrinhoService


class PedidoService:

    def __init__(self, service):
        self.service = service

    def confirmar_compra(self, cliente):

        id_cliente = cliente.get_id()

        carrinho = CarrinhoService.obter_carrinho(id_cliente)

        if not carrinho:
            return False, "O carrinho está vazio."

        itens = []

        for produto_id, quantidade in carrinho.items():

            produto = self.service.produto_listar_id(produto_id)

            if produto is None:
                return False, "Um produto do carrinho não existe mais."

            if quantidade <= 0:
                return False, "Quantidade inválida."

            if produto.get_estoque() < quantidade:
                return False, (
                    f"Estoque insuficiente para "
                    f"{produto.get_descricao()}."
                )

            itens.append({
                "produto_id": produto.get_id(),
                "descricao": produto.get_descricao(),
                "preco": produto.get_preco(),
                "quantidade": quantidade,
                "imagem": produto.get_imagem()
            })

        try:
            pedido = self.service.pedido_confirmar_compra(
                cliente,
                itens
            )

            # Limpa somente o carrinho deste cliente.
            CarrinhoService.limpar(id_cliente)

            return True, pedido

        except Exception as erro:
            return False, str(erro)