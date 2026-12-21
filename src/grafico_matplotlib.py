import matplotlib.pyplot as plt


def grafico_matplotlib(data, paises):
    """Evolución de la esperanza de vida por país (Matplotlib)."""
    fig, ax = plt.subplots(figsize=(10, 5))
    for pais in paises:
        df_pais = data[data["country"] == pais]
        ax.plot(
            df_pais["year"],
            df_pais["lifeExp"],
            marker="o",
            markersize=4,
            linewidth=2,
            label=pais,
        )
    ax.set_title(
        "Evolución de la Esperanza de Vida", fontsize=16, pad=20, fontweight="bold"
    )
    ax.set_xlabel("Año", fontsize=12)
    ax.set_ylabel("Años de Vida", fontsize=12)
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(title="Países", frameon=False, loc="upper left")
    return fig
