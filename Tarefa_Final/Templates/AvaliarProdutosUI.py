import streamlit as st

from service_provider import obter_service

s = obter_service()

st.title("⭐ Avaliar produtos")

usuario = st.session_state.usuario
id_cliente = usuario.get_id()

pedidos = s.pedido_listar_cliente(id_cliente)

produtos_avaliaveis = {}

for pedido in pedidos:

    if pedido.get_status() != "Pedido entregue":
        continue

    for item in pedido.get_itens():

        id_produto = item["produto_id"]

        # Não permite avaliar novamente.
        avaliacao = s.avaliacao_dao.Listar_Cliente_Produto(
            id_cliente,
            id_produto
        )

        produto = s.produto_listar_id(id_produto)

        if produto is not None and avaliacao is None:
            produtos_avaliaveis[id_produto] = produto.get_descricao()


if not produtos_avaliaveis:
    st.info("Não existem produtos disponíveis para avaliação.")
    st.stop()


with st.form("form_avaliacao"):

    id_produto = st.selectbox(
        "Produto",
        options=list(produtos_avaliaveis.keys()),
        format_func=lambda id: produtos_avaliaveis[id]
    )

    nota = st.slider(
        "Sua nota",
        min_value=1,
        max_value=5,
        value=5,
        help="1 estrela: ruim | 5 estrelas: excelente"
    )

    comentario = st.text_area(
        "Comentário (opcional)",
        placeholder="Conte o que achou do produto..."
    )

    enviar = st.form_submit_button(
        "Enviar avaliação",
        use_container_width=True
    )


if enviar:

    try:
        s.produto_avaliar(
            id_cliente,
            id_produto,
            nota,
            comentario
        )

        st.success("Avaliação registrada com sucesso!")
        st.rerun()

    except Exception as erro:
        st.error(str(erro))