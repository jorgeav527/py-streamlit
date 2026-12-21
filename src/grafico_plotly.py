import plotly.express as px


def grafico_plotly(data, year):
    """Relación PIB per cápita vs esperanza de vida (Plotly)."""
    dato = data[data["year"] == year]
    fig = px.scatter(
        dato,
        x="gdpPercap",
        y="lifeExp",
        color="continent",
        hover_name="country",
        log_x=True,
        labels={
            "gdpPercap": "PIB per cápita (escala log)",
            "lifeExp": "Esperanza de vida",
            "continent": "Continente",
        },
        title=f"PIB per cápita vs esperanza de vida ({year})",
    )
    return fig
