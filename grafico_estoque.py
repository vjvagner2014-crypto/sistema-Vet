
import matplotlib.pyplot as plt

estoque_agrupado = {}
produtos_agrupados = []
quantidades_agrupadas = []
alertas = []

with open("estoque.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()
    linhas = conteudo.splitlines()

    for linha in linhas:
        campos = linha.split(",")

        produto = campos[0]
        quantidade = int(campos[1])

        if campos[2].strip().isdigit():
            minimo = int(campos[2])
        else:
            minimo = 0

        lote = campos[4] if len(campos) > 4 else "Não informado"

        # Agrupamento das quantidades por produto
        if produto not in estoque_agrupado:
            estoque_agrupado[produto] = {
                "quantidade": 0
            }

        estoque_agrupado[produto]["quantidade"] += quantidade

        # Verificação do estoque mínimo de cada lote
        if minimo > 0:
            if quantidade < minimo:
                situacao = "ABAIXO DO MÍNIMO"
            elif quantidade == minimo:
                situacao = "NO MÍNIMO"
            elif quantidade <= minimo * 1.2:
                situacao = "PRÓXIMO DO MÍNIMO"
            else:
                situacao = None

            if situacao is not None:
                alertas.append({
                    "produto": produto,
                    "lote": lote,
                    "quantidade": quantidade,
                    "minimo": minimo,
                    "situacao": situacao
                })


# Preparação dos dados para o gráfico
for produto, dados in estoque_agrupado.items():
    produtos_agrupados.append(produto)
    quantidades_agrupadas.append(dados["quantidade"])


# Criação das duas áreas do painel
altura_alertas = max(2.2, len(alertas) * 0.55 + 0.8)

fig, (ax_grafico, ax_alertas) = plt.subplots(
    2,
    1,
    figsize=(12, 5 + altura_alertas),
    gridspec_kw={"height_ratios": [4, altura_alertas]}
)


# Gráfico principal
barras = ax_grafico.bar(
    produtos_agrupados,
    quantidades_agrupadas,
    color="green",
    width=0.4
)

ax_grafico.bar_label(barras, color="black", fontsize=9)
ax_grafico.set_ylabel("Quantidade")
ax_grafico.set_title("Quantidade atual em estoque")
ax_grafico.tick_params(axis="x", rotation=45)


# Área de alertas
ax_alertas.axis("off")
ax_alertas.set_title(
    "Alertas de estoque mínimo",
    loc="left",
    fontsize=13
)

if alertas:
    for indice, alerta in enumerate(alertas):

        mensagem = (
            f"{alerta['produto']} | "
            f"Lote: {alerta['lote']} | "
            f"Atual: {alerta['quantidade']} | "
            f"Mínimo: {alerta['minimo']} | "
            f"\n{alerta['situacao']}"
        )

        if alerta["situacao"] == "ABAIXO DO MÍNIMO":
            cor = "red"
        else:
            cor = "darkorange"

        posicao = 0.95 - indice * (0.75 / max(len(alertas), 1))

        ax_alertas.text(
            0.02,
            posicao,
            mensagem,
            transform=ax_alertas.transAxes,
            fontsize=10,
            color=cor,
            va="top",
            bbox=dict(
                boxstyle="round,pad=0.5",
                facecolor="lightgray",
                edgecolor="red",
                linewidth=2.0
            )
        )
else:
    ax_alertas.text(
        0.02,
        0.65,
        "Nenhum lote abaixo ou próximo do estoque mínimo.",
        transform=ax_alertas.transAxes,
        fontsize=11
    )


fig.tight_layout()
plt.show()
