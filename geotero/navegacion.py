"""Configuración de las páginas de GeoTero."""

import streamlit as st

from geotero.pagina_terremotos import mostrar_pagina_terremotos
from geotero.pagina_volcanes import mostrar_pagina_volcanes


pagina_terremotos = st.Page(
    mostrar_pagina_terremotos,
    title="Terremotos",
    icon="🌍"
)

pagina_volcanes = st.Page(
    mostrar_pagina_volcanes,
    title="Volcanes",
    icon="🌋"
)