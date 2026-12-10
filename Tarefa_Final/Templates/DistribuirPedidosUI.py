import streamlit as st
from service_provider import obter_service
s=obter_service(); st.title("Distribuir pedidos"); entregadores=s.entregador_listar()
for p in s.pedido_listar():
    with st.container(border=True):
        st.write(f"Pedido #{p.get_id()} • {p.get_nome_cliente()} • R$ {p.get_total():.2f}")
        st.write("Status:",p.get_status(),"| Entregador:",p.get_nome_entregador() or "Não atribuído")
        if entregadores and p.get_status()!="Pedido entregue":
            op={"Não atribuído":None,**{f"{e.get_nome()} (#{e.get_id()})":e.get_id() for e in entregadores}}
            atual=next((k for k,v in op.items() if v==p.get_id_entregador()),"Não atribuído")
            sel=st.selectbox("Entregador",list(op),index=list(op).index(atual),key=f"e{p.get_id()}")
            if st.button("Salvar distribuição",key=f"d{p.get_id()}"): s.pedido_atribuir_entregador(p.get_id(),op[sel]); st.rerun()
        if p.get_status()=="Pedido realizado":
            if p.get_id_entregador() is None: st.warning("Atribua um entregador antes de enviar o pedido.")
            elif st.button("Marcar como enviado",key=f"s{p.get_id()}"): s.pedido_atualizar_status(p.get_id(),"Pedido enviado"); st.rerun()
