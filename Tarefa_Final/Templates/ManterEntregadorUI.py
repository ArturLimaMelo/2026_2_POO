import streamlit as st
from service_provider import obter_service
from Excecoes import RegraNegocioException
s=obter_service(); st.title("Gerenciar entregadores")
aba=st.radio("Operação",["Cadastrar","Listar","Excluir"],horizontal=True)
if aba=="Cadastrar":
    with st.form("novo_entregador"):
        nome=st.text_input("Nome"); email=st.text_input("E-mail"); telefone=st.text_input("Telefone"); senha=st.text_input("Senha",type="password"); ok=st.form_submit_button("Cadastrar")
    if ok:
        try: s.cadastrar_entregador(nome,email,telefone,senha); st.success("Entregador cadastrado.")
        except RegraNegocioException as e: st.error(str(e))
elif aba=="Listar": st.dataframe([{"ID":u.get_id(),"Nome":u.get_nome(),"E-mail":u.get_email(),"Telefone":u.get_telefone()} for u in s.entregador_listar()],hide_index=True)
else:
    us=s.entregador_listar()
    if us:
        op={f"{u.get_id()} - {u.get_nome()}":u.get_id() for u in us}; escolha=st.selectbox("Entregador",list(op))
        if st.button("Excluir",type="primary"):
            try: s.entregador_excluir(op[escolha]); st.success("Excluído."); st.rerun()
            except RegraNegocioException as e: st.error(str(e))
    else: st.info("Nenhum entregador cadastrado.")
