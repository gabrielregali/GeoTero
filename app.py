
"""GeoTero - Monitor de fenómenos naturales."""

import streamlit as st

from geotero.inicio import mostrar_inicio
from geotero.navegacion import (
    pagina_terremotos,
    pagina_volcanes,
    pagina_tsunamis,
    pagina_integracion
)


st.set_page_config(
    page_title="GeoTero",
    page_icon="🌎",
    layout="wide"
)

pagina_inicio = st.Page(
    mostrar_inicio,
    title="Inicio",
    icon="🏠",
    default=True
)

paginas = {
    "GeoTero": [
        pagina_inicio,
        pagina_terremotos,
        pagina_volcanes,
        pagina_tsunamis,
        pagina_integracion
    ]
}

navegacion = st.navigation(paginas)

navegacion.run()
