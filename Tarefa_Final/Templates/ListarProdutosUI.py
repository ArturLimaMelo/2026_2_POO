import streamlit as st
import base64

from service_provider import obter_service
from CarrinhoService import CarrinhoService

s = obter_service()

st.title("Produtos disponíveis")

cats = {
    c.get_id(): c.get_descricao()
    for c in s.categoria_listar()
}

ps = s.produto_listar()

if not ps:
    st.info("Nenhum produto cadastrado.")
    st.stop()

for p in ps:

    if p.get_estoque() <= 0:
        continue

    with st.container(border=True):

        c1, c2 = st.columns([1, 3])

        with c1:
            if p.get_imagem():
                try:
                    st.image(
                        base64.b64decode(p.get_imagem()),
                        use_container_width=True
                    )
                except Exception:
                    st.caption("Imagem indisponível")

        with c2:
            st.subheader(p.get_descricao())

            st.write(
                "Categoria:",
                cats.get(p.get_idCategoria(), "Não encontrada")
            )

            # Avaliações
            media = s.produto_calcular_media(p.get_id())
            quantidade = s.produto_quantidade_avaliacoes(p.get_id())

            if quantidade > 0:
                st.write(
                    f"⭐ **{media:.1f}/5** "
                    f"({quantidade} avaliações)"
                )
            else:
                st.caption("Ainda sem avaliações.")

            st.write(f"Preço: R$ {p.get_preco():.2f}")
            st.write("Estoque:", p.get_estoque())

            q = st.number_input(
                "Quantidade",
                min_value=1,
                max_value=p.get_estoque(),
                value=1,
                key=f"q{p.get_id()}"
            )

            if st.button(
                "Adicionar ao carrinho",
                key=f"add{p.get_id()}"
            ):

                id_cliente = st.session_state.usuario.get_id()

                CarrinhoService.adicionar(
                    id_cliente,
                    p.get_id(),
                    q
                )

                st.success("Adicionado ao carrinho!")
                st.rerun()