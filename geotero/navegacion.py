
"""Configuración de las páginas de GeoTero."""

import streamlit as st

from geotero.pagina_terremotos import mostrar_pagina_terremotos
from geotero.pagina_volcanes import mostrar_pagina_volcanes
from geotero.pagina_tsunamis import mostrar_pagina_tsunamis
from geotero.pagina_integracion import mostrar_pagina_integracion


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

pagina_tsunamis = st.Page(
    mostrar_pagina_tsunamis,
    title="Tsunamis",
    icon="🌊"
)

pagina_integracion = st.Page(
    mostrar_pagina_integracion,
    title="Integración",
    icon="🌐"
)
