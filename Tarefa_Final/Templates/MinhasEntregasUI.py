import streamlit as st
from service_provider import obter_service
s=obter_service(); u=st.session_state.usuario; st.title("Minhas entregas")
pedidos=s.pedido_listar_entregador(u.get_id())
if not pedidos: st.info("Você não possui entregas atribuídas.")
for p in pedidos:
    with st.container(border=True):
        st.subheader(f"Pedido #{p.get_id()} — {p.get_nome_cliente()}"); st.write("Data:",p.get_data(),"| Status:",p.get_status())
        st.write(", ".join(f"{i['descricao']} x{i['quantidade']}" for i in p.get_itens()))
        if p.get_status()=="Pedido enviado" and st.button("Confirmar entrega",key=f"c{p.get_id()}"): s.pedido_atualizar_status(p.get_id(),"Pedido entregue",u.get_id()); st.rerun()
