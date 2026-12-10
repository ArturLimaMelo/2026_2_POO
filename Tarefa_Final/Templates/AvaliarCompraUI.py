import streamlit as st
from service_provider import obter_service
s=obter_service(); u=st.session_state.usuario; st.title("Avaliar compras")
pedidos=[p for p in s.pedido_listar_cliente(u.get_id()) if p.get_status()=="Pedido entregue"]
if not pedidos: st.info("As avaliações ficam disponíveis após a entrega.")
for p in pedidos:
    with st.form(f"a{p.get_id()}"):
        st.write(f"Pedido #{p.get_id()}"); nota=st.slider("Nota",1,5,5); comentario=st.text_area("Comentário"); ok=st.form_submit_button("Enviar avaliação")
    if ok:
        try: s.pedido_avaliar(p.get_id(),u.get_id(),nota,comentario); st.success("Avaliação registrada.")
        except Exception as e: st.error(str(e))
