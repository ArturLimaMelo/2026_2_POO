
import streamlit as st
from service_provider import obter_service

s = obter_service()
u = st.session_state.usuario

st.title("⭐ Avaliar compras")

pedidos = [
    p for p in s.pedido_listar_cliente(u.get_id())
    if p.get_status() == "Pedido entregue"
]

if not pedidos:
    st.info("As avaliações ficam disponíveis após a entrega.")

for pedido in pedidos:

    st.subheader(f"Pedido #{pedido.get_id()}")

    for item in pedido.get_itens():

        id_produto = item["produto_id"]
        produto = s.produto_listar_id(id_produto)

        if produto is None:
            continue

        # Verifica se o cliente já avaliou esse produto.
        avaliacao = s.avaliacao_dao.Listar_Cliente_Produto(
            u.get_id(),
            id_produto
        )

        if avaliacao is not None:
            st.success(
                f"⭐ {produto.get_descricao()} — Você já avaliou este produto."
            )
            continue

        with st.form(
            f"avaliar_{pedido.get_id()}_{id_produto}"
        ):

            st.write(f"**Produto:** {produto.get_descricao()}")

            nota = st.slider(
                "Nota",
                min_value=1,
                max_value=5,
                value=5,
                key=f"nota_{pedido.get_id()}_{id_produto}"
            )

            comentario = st.text_area(
                "Comentário",
                key=f"comentario_{pedido.get_id()}_{id_produto}"
            )

            enviar = st.form_submit_button("Enviar avaliação")

        if enviar:
            try:
                s.produto_avaliar(
                    u.get_id(),
                    id_produto,
                    nota,
                    comentario
                )

                st.success("Avaliação registrada com sucesso!")
                st.rerun()

            except Exception as e:
                st.error(str(e))
