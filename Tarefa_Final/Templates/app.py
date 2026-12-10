import streamlit as st
from service_provider import obter_service
st.set_page_config(page_title="Comércio Eletrônico",layout="wide")
service=obter_service()
if "usuario" not in st.session_state: st.session_state.usuario=None
if "perfil" not in st.session_state: st.session_state.perfil=None
if st.session_state.usuario is None:
    pg=st.navigation([st.Page("LoginUI.py",title="Entrar",default=True),st.Page("CadastroUI.py",title="Abrir conta")]); pg.run()
else:
    u=st.session_state.usuario; perfil=st.session_state.perfil
    st.sidebar.title("Comércio Eletrônico"); st.sidebar.write(f"Usuário: **{u.get_nome()}**"); st.sidebar.write(f"Perfil: **{perfil.capitalize()}**")
    if st.sidebar.button("Sair do sistema",use_container_width=True):
        st.session_state.usuario=None; st.session_state.perfil=None; st.session_state.pop("carrinho",None); st.rerun()
    if perfil=="admin":
        paginas={"Administração":[st.Page("IndexUI.py",title="Início",default=True),st.Page("ManterClienteUI.py",title="Clientes"),st.Page("ManterCategoriaUI.py",title="Categorias"),st.Page("ManterProdutoUI.py",title="Produtos"),st.Page("ReajustarProdutoUI.py",title="Reajustar preços"),st.Page("ListarVendasUI.py",title="Vendas"),st.Page("ManterEntregadorUI.py",title="Entregadores"),st.Page("DistribuirPedidosUI.py",title="Distribuir pedidos")]}
    elif perfil=="entregador":
        paginas={"Entregas":[st.Page("MeuPerfilUI.py",title="Meu perfil",default=True),st.Page("MinhasEntregasUI.py",title="Minhas entregas")]}
    else:
        paginas={"Loja":[st.Page("ListarProdutosUI.py",title="Produtos",default=True),st.Page("CarrinhoUI.py",title="Meu carrinho"),st.Page("MinhasComprasUI.py",title="Minhas compras"),st.Page("MeuPerfilUI.py",title="Meu perfil"),st.Page("AvaliarCompraUI.py",title="Avaliar compras")]}
    pg=st.navigation(paginas); pg.run()
