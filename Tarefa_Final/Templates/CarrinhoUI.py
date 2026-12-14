import streamlit as st
import base64

from service_provider import obter_service, obter_pedido_service
from CarrinhoService import CarrinhoService


# ============================================================
# CONFIGURAÇÃO
# ============================================================

s = obter_service()
ps = obter_pedido_service()

u = st.session_state.usuario
id_cliente = u.get_id()

st.title("🛒 Meu carrinho")


# ============================================================
# CARRINHO
# ============================================================

cart = CarrinhoService.obter_carrinho(id_cliente)

if not cart:
    st.info("Seu carrinho está vazio.")
    st.stop()


total = 0

for pid, q in list(cart.items()):

    p = s.produto_listar_id(pid)

    if p is None:
        CarrinhoService.remover(id_cliente, pid)
        continue

    with st.container(border=True):

        c1, c2 = st.columns([1, 3])

        # Imagem do produto
        with c1:
            if p.get_imagem():
                try:
                    imagem = base64.b64decode(p.get_imagem())
                    st.image(imagem, use_container_width=True)
                except Exception:
                    st.caption("Imagem indisponível")

        # Informações do produto
        with c2:
            st.subheader(p.get_descricao())

            preco = p.get_preco()
            subtotal = preco * q
            total += subtotal

            st.write(f"Preço unitário: R$ {preco:.2f}")
            st.write(f"Subtotal: R$ {subtotal:.2f}")
            st.write(f"Estoque disponível: {p.get_estoque()}")

            # Quantidade
            if p.get_estoque() > 0:

                quantidade_maxima = p.get_estoque()

                nova_quantidade = st.number_input(
                    "Quantidade",
                    min_value=1,
                    max_value=quantidade_maxima,
                    value=min(q, quantidade_maxima),
                    step=1,
                    key=f"cart_{id_cliente}_{pid}"
                )

                if nova_quantidade != q:
                    CarrinhoService.alterar_quantidade(
                        id_cliente,
                        pid,
                        nova_quantidade
                    )
                    st.rerun()

            else:
                st.warning("Produto sem estoque disponível.")

            # Remover produto
            if st.button(
                "Remover",
                key=f"rem_{id_cliente}_{pid}"
            ):
                CarrinhoService.remover(id_cliente, pid)
                st.rerun()


# ============================================================
# TOTAL E FINALIZAÇÃO
# ============================================================

st.divider()

st.subheader(f"Total: R$ {total:.2f}")

if st.button(
    "Confirmar compra",
    type="primary",
    use_container_width=True
):

    sucesso, resultado = ps.confirmar_compra(u)

    if sucesso:
        st.success(f"Pedido #{resultado.get_id()} realizado com sucesso!")
        st.rerun()

    else:
        st.error(resultado)