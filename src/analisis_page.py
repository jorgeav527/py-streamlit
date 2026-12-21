import io

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
from bokeh.embed import file_html
from bokeh.resources import CDN

import grafico_altair
import grafico_bokeh
import grafico_matplotlib
import grafico_plotly


def cargar_datos():
    st.subheader("Carga de datos")
    archivo = st.file_uploader("Sube tu propio dataset (CSV)", type="csv")

    if archivo is None:
        df = pd.read_csv("data/gapminder.csv")
        st.info("Usando el dataset de ejemplo `data/gapminder.csv`.")
    else:
        df = pd.read_csv(archivo)
        st.success(f"Usando tu archivo: {archivo.name}")

    st.dataframe(df.sample(5), width="stretch")
    return df


def render():
    st.header("📊 Análisis de datos")
    st.write(
        "El flujo típico de un analista: **cargar → explorar → graficar**. "
        "Puedes subir tu CSV o trabajar con el dataset de ejemplo."
    )

    df = cargar_datos()

    st.subheader("Resumen del dataset")
    buffer = io.StringIO()
    df.info(buf=buffer)
    st.text(buffer.getvalue())

    # --- Evolución de la esperanza de vida (misma pregunta, dos librerías) ---
    st.subheader("Gráfico Matplotlib (evolución)")
    st.caption(
        "Pregunta: ¿Cómo ha cambiado la esperanza de vida a lo largo del tiempo "
        "en los países que comparamos?"
    )
    paises_disponibles = sorted(df["country"].unique())
    paises = st.multiselect(
        "Selecciona los países a comparar:",
        options=paises_disponibles,
        default=paises_disponibles[:4],
    )

    if paises:
        fig = grafico_matplotlib.grafico_matplotlib(df, paises)
        st.pyplot(fig)
        plt.close(fig)
    else:
        st.warning("Selecciona al menos un país.")

    st.subheader("Gráfico Bokeh (evolución)")
    st.caption(
        "Pregunta: ¿Cómo ha cambiado la esperanza de vida a lo largo del tiempo "
        "en los países que comparamos?"
    )
    if paises:
        p = grafico_bokeh.grafico_bokeh(df, paises)
        components.html(file_html(p, CDN, "Bokeh"), height=430)
    else:
        st.warning("Selecciona al menos un país.")

    # --- PIB per cápita vs esperanza de vida (misma pregunta, dos librerías) ---
    years = sorted(df["year"].unique())
    year = st.select_slider("Selecciona el año", options=years, value=years[-1])

    st.subheader("Gráfico Altair (interactivo)")
    st.caption(
        "Pregunta: ¿Los países con mayor PIB per cápita tienden a tener mayor "
        "esperanza de vida en el año seleccionado?"
    )
    if year:
        chart = grafico_altair.grafico_altair(df, year)
        st.altair_chart(chart, width="stretch")
    else:
        st.warning("Selecciona al menos un año.")

    st.subheader("Gráfico Plotly (interactivo)")
    st.caption(
        "Pregunta: ¿Los países con mayor PIB per cápita tienden a tener mayor "
        "esperanza de vida en el año seleccionado?"
    )
    if year:
        fig_plotly = grafico_plotly.grafico_plotly(df, year)
        st.plotly_chart(fig_plotly, width="stretch")
    else:
        st.warning("Selecciona al menos un año.")
