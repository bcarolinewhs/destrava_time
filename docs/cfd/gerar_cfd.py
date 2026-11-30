"""Gera o CFD (Cumulative Flow Diagram) a partir de docs/cfd/snapshots.csv.

Como usar:
  1. Todo dia de trabalho, antes da aula, conte os cards em cada coluna do board
     do Notion e acrescente UMA linha no snapshots.csv (data no formato AAAA-MM-DD).
  2. Instale uma vez:  pip install matplotlib
  3. Rode:  python docs/cfd/gerar_cfd.py
  O gráfico é salvo em docs/cfd/cfd.png.
"""
import csv
import os
from datetime import datetime

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

pasta = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(pasta, "snapshots.csv"), encoding="utf-8") as f:
    linhas = list(csv.DictReader(f))

colunas = ["Concluído", "Em teste", "Em andamento", "Pronto para Dev", "Product Backlog"]
cores = ["#2E7D4F", "#7CB342", "#3B5BDB", "#F2B134", "#B0B7BD"]
datas = [datetime.strptime(l["data"], "%Y-%m-%d") for l in linhas]
series = [[int(l[c]) for l in linhas] for c in colunas]

fig, ax = plt.subplots(figsize=(10, 5))
ax.stackplot(datas, *series, labels=colunas, colors=cores)
for d in datas:
    ax.axvline(d, color="white", lw=1.2, ls="--")
ax.set_xticks(datas)
ax.set_xticklabels([d.strftime("%d/%m") for d in datas])
ax.set_title("CFD do DestravaTime: cards por coluna (snapshots reais do board)")
fig.text(0.5, 0.01, "Cada linha tracejada é um snapshot real; entre eles o gráfico apenas liga os pontos (não há contagem diária).", ha="center", fontsize=8)
ax.set_ylabel("Quantidade de cards")
ax.legend(loc="upper left", ncol=3, fontsize=9)
fig.tight_layout(rect=(0, 0.03, 1, 1))
saida = os.path.join(pasta, "cfd.png")
fig.savefig(saida, dpi=160)
print("Gráfico salvo em", saida)
