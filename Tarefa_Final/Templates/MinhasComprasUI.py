import streamlit as st,base64
from service_provider import obter_service
s=obter_service(); u=st.session_state.usuario; st.title("Minhas compras"); pedidos=s.pedido_listar_cliente(u.get_id())
if not pedidos: st.info("Você ainda não realizou compras."); st.stop()
for p in reversed(pedidos):
    with st.expander(f"Pedido #{p.get_id()} — R$ {p.get_total():.2f}"):
        st.write("Data:",p.get_data()); st.write("Status:",p.get_status()); st.write("Entregador:",p.get_nome_entregador() or "Aguardando distribuição")
        for i in p.get_itens():
            c1,c2=st.columns([1,4])
            with c1:
                if i.get("imagem"):
                    try: st.image(base64.b64decode(i["imagem"]),use_container_width=True)
                    except Exception: pass
            with c2: st.write(f"{i['descricao']} | Qtd: {i['quantidade']} | R$ {i['preco']:.2f}")
        if p.get_avaliacao(): st.info(f"Avaliação: {p.get_avaliacao()['nota']}/5 — {p.get_avaliacao()['comentario']}")
        st.write(f"**Total: R$ {p.get_total():.2f}**")
