import streamlit as st, base64
from service_provider import obter_service
from Excecoes import RegraNegocioException
s=obter_service(); st.title("Cadastro de Produtos")
aba=st.radio("Operação",["Inserir","Listar","Atualizar","Excluir"],horizontal=True); cats=s.categoria_listar()
def imagem_upload(label):
    arq=st.file_uploader(label,type=["png","jpg","jpeg","webp"])
    return base64.b64encode(arq.getvalue()).decode("ascii") if arq else None
if aba=="Inserir":
    if not cats: st.warning("Cadastre uma categoria antes."); st.stop()
    op={f"{c.get_id()} - {c.get_descricao()}":c.get_id() for c in cats}
    with st.form("ins"):
        desc=st.text_input("Descrição"); preco=st.number_input("Preço (R$)",min_value=0.0); estoque=st.number_input("Estoque",min_value=0,step=1); cat=st.selectbox("Categoria",list(op))
        arquivo=st.file_uploader("Imagem do produto",type=["png","jpg","jpeg","webp"]); ok=st.form_submit_button("Cadastrar")
    if ok:
        try:
            img=base64.b64encode(arquivo.getvalue()).decode("ascii") if arquivo else None
            s.produto_inserir(desc,preco,estoque,op[cat],img); st.success("Produto cadastrado.")
        except RegraNegocioException as e: st.error(str(e))
elif aba=="Listar":
    for p in s.produto_listar():
        with st.container(border=True):
            if p.get_imagem():
                try: st.image(base64.b64decode(p.get_imagem()),width=140)
                except Exception: st.caption("Imagem inválida")
            st.write(f"#{p.get_id()} — {p.get_descricao()} | R$ {p.get_preco():.2f} | Estoque: {p.get_estoque()}")
elif aba=="Atualizar":
    ps=s.produto_listar()
    if not ps or not cats: st.info("Cadastre produtos e categorias primeiro."); st.stop()
    op={f"{p.get_id()} - {p.get_descricao()}":p.get_id() for p in ps}; sel=st.selectbox("Produto",list(op)); p=s.produto_listar_id(op[sel])
    cop={f"{c.get_id()} - {c.get_descricao()}":c.get_id() for c in cats}; ck=next(k for k,v in cop.items() if v==p.get_idCategoria())
    with st.form("upd"):
        desc=st.text_input("Descrição",p.get_descricao()); preco=st.number_input("Preço",min_value=0.0,value=float(p.get_preco())); estoque=st.number_input("Estoque",min_value=0,value=int(p.get_estoque())); cat=st.selectbox("Categoria",list(cop),index=list(cop).index(ck)); arq=st.file_uploader("Substituir imagem (opcional)",type=["png","jpg","jpeg","webp"]); ok=st.form_submit_button("Atualizar")
    if ok:
        try:
            img=base64.b64encode(arq.getvalue()).decode("ascii") if arq else None
            s.produto_atualizar(p.get_id(),desc,preco,estoque,cop[cat],img); st.success("Produto atualizado."); st.rerun()
        except RegraNegocioException as e: st.error(str(e))
else:
    ps=s.produto_listar()
    if ps:
        op={f"{p.get_id()} - {p.get_descricao()}":p.get_id() for p in ps}; sel=st.selectbox("Produto",list(op))
        if st.button("Excluir",type="primary"):
            try: s.produto_excluir(op[sel]); st.success("Excluído."); st.rerun()
            except RegraNegocioException as e: st.error(str(e))
    else: st.info("Nenhum produto.")
