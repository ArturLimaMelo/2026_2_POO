import streamlit as st,base64
from service_provider import obter_service
s=obter_service(); st.title("Vendas realizadas"); pedidos=s.pedido_listar()
if not pedidos: st.info("Nenhuma venda realizada."); st.stop()
st.dataframe([{"Pedido":p.get_id(),"Cliente":p.get_nome_cliente(),"Data":p.get_data(),"Total":f"R$ {p.get_total():.2f}","Status":p.get_status(),"Entregador":p.get_nome_entregador() or "Não atribuído"} for p in pedidos],hide_index=True)
st.subheader("Detalhes")
for p in reversed(pedidos):
    with st.expander(f"Pedido #{p.get_id()}"):
        st.write("Cliente:",p.get_nome_cliente()); st.write("Status:",p.get_status()); st.write("Entregador:",p.get_nome_entregador() or "Não atribuído")
        for i in p.get_itens():
            c1,c2=st.columns([1,4])
            with c1:
                if i.get("imagem"):
                    try: st.image(base64.b64decode(i["imagem"]),use_container_width=True)
                    except Exception: pass
            with c2: st.write(f"{i['descricao']} x{i['quantidade']} — R$ {i['preco']:.2f}")
        st.write(f"**Total: R$ {p.get_total():.2f}**")
