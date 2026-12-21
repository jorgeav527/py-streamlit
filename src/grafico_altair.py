import altair as alt


def grafico_altair(data, year):
    """Relación PIB per cápita vs esperanza de vida (Altair)."""
    chart = (
        alt.Chart(data[data["year"] == year])
        .mark_circle(size=60)
        .encode(
            x=alt.X("gdpPercap:Q", title="PIB per cápita"),
            y=alt.Y("lifeExp:Q", title="Esperanza de vida"),
            color="continent:N",
            tooltip=["country", "continent", "lifeExp", "gdpPercap"],
        )
        .interactive()
    )
    return chart
