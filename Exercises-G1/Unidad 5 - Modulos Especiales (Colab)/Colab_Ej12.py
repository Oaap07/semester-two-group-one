"""Unidad 5 - Colab (Ej. 12 - Matplotlib): Graficar barras, torta y dispersión (scatter)
usando los datos de Benja.
CONSEJO: Pídele a Benja el código de su DataFrame (df) apenas termine para no reescribir el
diccionario; el código de torta y dispersión ya viene casi resuelto en la guía."""

import matplotlib.pyplot as plt

datos = {
    "Variedad": ["Gala", "Fuji", "Granny Smith", "Red Delicious"],
    "Toneladas": [120, 95, 140, 80],
    "Precio_Por_Ton": [1500, 1800, 1300, 1600]
}

variedades = datos["Variedad"]
toneladas = datos["Toneladas"]
precios = datos["Precio_Por_Ton"]

fig, axs = plt.subplots(1, 3, figsize=(15, 5))

axs[0].bar(variedades, toneladas, color=["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFA07A"])
axs[0].set_title("Toneladas por Variedad")
axs[0].set_ylabel("Toneladas")

axs[1].pie(toneladas, labels=variedades, autopct="%1.1f%%", startangle=90)
axs[1].set_title("Distribución de Toneladas")

axs[2].scatter(toneladas, precios, s=100, c=["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFA07A"])
for i, txt in enumerate(variedades):
    axs[2].annotate(txt, (toneladas[i], precios[i]))
axs[2].set_xlabel("Toneladas")
axs[2].set_ylabel("Precio por Tonelada")
axs[2].set_title("Toneladas vs Precio")

plt.tight_layout()
plt.show()
