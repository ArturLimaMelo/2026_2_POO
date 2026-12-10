import streamlit as st,base64
from service_provider import obter_service,obter_pedido_service
from CarrinhoService import CarrinhoService
s=obter_service(); ps=obter_pedido_service(); u=st.session_state.usuario; st.title("Meu carrinho"); cart=CarrinhoService.obter_carrinho()
if not cart: st.info("Seu carrinho está vazio."); st.stop()
total=0
for pid,q in list(cart.items()):
    p=s.produto_listar_id(pid)
    if p is None: CarrinhoService.remover(pid); continue
    sub=p.get_preco()*q; total+=sub
    with st.container(border=True):
        c1,c2=st.columns([1,3])
        with c1:
            if p.get_imagem():
                try: st.image(base64.b64decode(p.get_imagem()),use_container_width=True)
                except Exception: pass
        with c2:
            st.subheader(p.get_descricao()); st.write(f"Preço unitário: R$ {p.get_preco():.2f} | Subtotal: R$ {sub:.2f}")
            nq=st.number_input("Quantidade",1,max(1,p.get_estoque()),min(q,max(1,p.get_estoque())),key=f"cart{pid}")
            if nq!=q: CarrinhoService.alterar_quantidade(pid,nq); st.rerun()
            if st.button("Remover",key=f"rem{pid}"): CarrinhoService.remover(pid); st.rerun()
st.divider(); st.subheader(f"Total: R$ {total:.2f}")
if st.button("Confirmar compra",type="primary",use_container_width=True):
    ok,result=ps.confirmar_compra(u)
    if ok: st.success(f"Pedido #{result.get_id()} realizado."); st.rerun()
    else: st.error(result)
