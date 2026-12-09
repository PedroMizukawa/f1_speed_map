import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.animation import FuncAnimation
import tif1

GP = input("Digite o circuito a ser analisado:")
Ano = int(input("Digite o ano:"))
Piloto1 = input("Piloto 1: ")
Piloto2 = input("Piloto 2: ")

session = tif1.get_session(Ano, GP, "Qualifying")
tel1 = session.get_driver(Piloto1).get_fastest_lap_tel()
tel2 = session.get_driver(Piloto2).get_fastest_lap_tel()

def tabela(piloto):
    x = piloto["X"].to_numpy()
    y = piloto["Y"].to_numpy()
    speed = piloto["Speed"].to_numpy()
    return x, y, speed

def criacarro( x, y, ax, cor):
    ponto, = ax.plot(x[0], y[0], marker="o", markersize=12,
        color=cor, markeredgecolor="black")
    return ponto

x, y, speed= tabela(tel1)
x1, y1, speed1 = tabela(tel2)

points = np.array([x, y]).T.reshape(-1, 1, 2)
segments = np.concatenate([points[:-1], points[1:]], axis=1)

norm = plt.Normalize(speed.min(), speed.max())
lc = LineCollection(segments, cmap="plasma", norm=norm, linewidth=4)
lc.set_array(speed[:-1])
    
fig, ax = plt.subplots(figsize=(10, 8))   # o "ax" passa a existir aqui
ax.add_collection(lc)
ax.set_xlim(x.min() - 500, x.max() + 500)
ax.set_ylim(y.min() - 500, y.max() + 500)
ax.set_aspect("equal")
ax.axis("off")
fig.colorbar(lc, ax=ax, orientation="horizontal", label="Velocidade (km/h)")

texto = ax.text(
    0.02, 0.95,                      # posição: 2% da esquerda, 95% da altura
    f"{Piloto1}: {speed[0]:.0f} km/h",
    transform=ax.transAxes,          # coordenadas em fração do gráfico (0 a 1)
    fontsize=14,
    color="blue",                    # mesma cor da bolinha
    va="top",
)

texto1 = ax.text(
    0.02, 0.88,                    # posição: 2% da esquerda, 95% da altura
    f"{Piloto2}: {speed1[0]:.0f} km/h",
    transform=ax.transAxes,          # coordenadas em fração do gráfico (0 a 1)
    fontsize=14,
    color="orange",                    # mesma cor da bolinha
    va="top",
)

ponto = criacarro(x, y, ax, "blue")
ponto1 = criacarro(x1, y1, ax, "orange")
def atualizar(i):
    ponto.set_data([x[i]], [y[i]])  
    ponto1.set_data([x1[i]], [y1[i]])     # set_data quer sequências, não números soltos
    texto.set_text(f"{Piloto1}: {speed[i]:.0f} km/h") 
    texto1.set_text(f"{Piloto2}: {speed1[i]:.0f} km/h") 
    return (ponto, ponto1, texto, texto1)                      # necessário só se usar blit=True

anim = FuncAnimation(
    fig,
    atualizar,
    frames=min(len(x), len(x1)),     # quadros 0, 1, 2, ..., len(px)-1
    interval=120,        # milissegundos entre quadros
    blit=True,
)

ax.set_title(f"{GP} - ({Ano}) {Piloto1} &&  {Piloto2}")

plt.show()   # sempre a última linha