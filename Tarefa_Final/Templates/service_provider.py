
import sys
from pathlib import Path

import streamlit as st

# Adiciona a pasta Tarefa_Final ao caminho de importação.
PASTA_PROJETO = Path(__file__).resolve().parent.parent
if str(PASTA_PROJETO) not in sys.path:
    sys.path.insert(0, str(PASTA_PROJETO))

from Service import Service
from PedidoService import PedidoService


@st.cache_resource
def obter_service():
    return Service()


@st.cache_resource
def obter_pedido_service():
    return PedidoService(obter_service())
