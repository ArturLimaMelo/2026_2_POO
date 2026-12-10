import streamlit as st
from service_provider import obter_service
from Excecoes import RegraNegocioException
service=obter_service(); usuario=st.session_state.usuario
st.title("Meu perfil")
with st.form("perfil"):
    nome=st.text_input("Nome",usuario.get_nome()); telefone=st.text_input("Telefone",usuario.get_telefone()); email=st.text_input("E-mail",usuario.get_email())
    salvar=st.form_submit_button("Salvar alterações")
if salvar:
    try: service.cliente_atualizar(usuario.get_id(),nome,email,telefone); st.success("Perfil atualizado."); st.rerun()
    except RegraNegocioException as e: st.error(str(e))
