import streamlit as st
from service_provider import obter_service
from Excecoes import RegraNegocioException
service=obter_service(); st.title("Abrir conta")
tipo=st.radio("Tipo de conta",["Cliente","Entregador"],horizontal=True)
with st.form("form_cadastro"):
    nome=st.text_input("Nome"); email=st.text_input("E-mail"); telefone=st.text_input("Telefone"); senha=st.text_input("Senha",type="password"); confirmar=st.text_input("Confirmar senha",type="password")
    cadastrar=st.form_submit_button("Criar conta",use_container_width=True)
if cadastrar:
    if senha!=confirmar: st.error("As senhas não coincidem.")
    elif len(senha)<6: st.warning("A senha deve possuir pelo menos 6 caracteres.")
    else:
        try:
            if tipo=="Entregador": service.cadastrar_entregador(nome,email,telefone,senha)
            else: service.cadastrar_cliente(nome,email,telefone,senha)
            st.success("Conta criada com sucesso!"); st.page_link("LoginUI.py",label="Ir para o login")
        except RegraNegocioException as e: st.error(str(e))
st.divider(); st.page_link("LoginUI.py",label="Voltar para o login")
