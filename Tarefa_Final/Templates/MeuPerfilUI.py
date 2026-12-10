import streamlit as st
from service_provider import obter_service
from Excecoes import RegraNegocioException
s=obter_service(); u=st.session_state.usuario; perfil=st.session_state.perfil; st.title("Meu perfil")
with st.form("form_meu_perfil"):
    nome=st.text_input("Nome",u.get_nome()); email=st.text_input("E-mail",u.get_email()); telefone=st.text_input("Telefone",u.get_telefone()); ok=st.form_submit_button("Salvar alterações")
if ok:
    try: s.usuario_atualizar_perfil(u,perfil,nome,email,telefone); st.success("Perfil atualizado."); st.rerun()
    except RegraNegocioException as e: st.error(str(e))
