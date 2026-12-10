import streamlit as st,base64
from service_provider import obter_service
from CarrinhoService import CarrinhoService
s=obter_service(); st.title("Produtos disponíveis"); cats={c.get_id():c.get_descricao() for c in s.categoria_listar()}; ps=s.produto_listar()
if not ps: st.info("Nenhum produto cadastrado."); st.stop()
for p in ps:
    if p.get_estoque()<=0: continue
    with st.container(border=True):
        c1,c2=st.columns([1,3])
        with c1:
            if p.get_imagem():
                try: st.image(base64.b64decode(p.get_imagem()),use_container_width=True)
                except Exception: st.caption("Imagem indisponível")
        with c2:
            st.subheader(p.get_descricao()); st.write("Categoria:",cats.get(p.get_idCategoria(),"Não encontrada")); st.write(f"Preço: R$ {p.get_preco():.2f}"); st.write("Estoque:",p.get_estoque())
            q=st.number_input("Quantidade",1,p.get_estoque(),1,key=f"q{p.get_id()}")
            if st.button("Adicionar ao carrinho",key=f"add{p.get_id()}"): CarrinhoService.adicionar(p.get_id(),q); st.success("Adicionado."); st.rerun()
