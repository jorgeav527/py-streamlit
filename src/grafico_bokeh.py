from bokeh.palettes import Category10
from bokeh.plotting import figure


def grafico_bokeh(data, paises):
    """Evolución de la esperanza de vida por país (Bokeh)."""
    p = figure(
        title="Evolución de la Esperanza de Vida",
        x_axis_label="Año",
        y_axis_label="Años de Vida",
        height=400,
    )
    colores = Category10[10]
    for i, pais in enumerate(paises):
        df_pais = data[data["country"] == pais].sort_values("year")
        color = colores[i % len(colores)]
        p.line(
            df_pais["year"],
            df_pais["lifeExp"],
            legend_label=pais,
            line_width=2,
            color=color,
        )
        p.scatter(df_pais["year"], df_pais["lifeExp"], size=6, color=color)
    p.legend.location = "top_left"
    p.legend.click_policy = "hide"
    return p
