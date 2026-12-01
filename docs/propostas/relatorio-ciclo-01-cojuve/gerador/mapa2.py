import json, math, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Patch
from matplotlib.lines import Line2D
import matplotlib.patheffects as pe
import xml.etree.ElementTree as ET
from shapely.geometry import LineString, Polygon as SPolygon, box
from shapely.ops import split
src, out = sys.argv[1], sys.argv[2]
entorno = sys.argv[3] if len(sys.argv) > 3 else None
d = json.load(open(src))
lat0 = -12.8618; k = math.cos(math.radians(lat0))
# recorte do mapa: a comunidade e o bairro em volta (Periperi)
X0, X1, Y0, Y1 = -38.4818, -38.4764, -12.8648, -12.8592
cores = {
 "Limite da comunidade": ("#FFF4E0", "#C2410C"),
 "Prédio de apartamentos": ("#9CA3AF", "#4B5563"),
 "Escola (terreno)": ("#FDE68A", "#B45309"),
 "Prédio da escola": ("#F59E0B", "#92400E"),
 "Quadra esportiva": ("#86EFAC", "#15803D"),
 "Praça": ("#BBF7D0", "#15803D"),
 "Área verde (gramado)": ("#A7F3D0", "#047857"),
 "Parquinho": ("#C4B5FD", "#6D28D9"),
 "Academia ao ar livre": ("#C4B5FD", "#6D28D9"),
 "Estacionamento": ("#E5E7EB", "#9CA3AF"),
 "Quiosque": ("#FCA5A5", "#B91C1C"),
 "Cobertura": ("#E5E7EB", "#6B7280"),
 "Usina solar no telhado": ("#93C5FD", "#1D4ED8"),
 "Caixa d'água no telhado": ("#BAE6FD", "#0369A1"),
}
ordem = list(cores)
fig, ax = plt.subplots(figsize=(9, 9), dpi=200)
fig.patch.set_facecolor("white")
def polys(g):
    if g["type"] == "Polygon": return [g["coordinates"]]
    if g["type"] == "MultiPolygon": return g["coordinates"]
    return []
def fundo(ax, osm):
    r = ET.parse(osm).getroot()
    nos = {e.get("id"): (float(e.get("lon")), float(e.get("lat"))) for e in r.iter("node")}
    vias = {}
    for w in r.iter("way"):
        t = {x.get("k"): x.get("v") for x in w.iter("tag")}
        c = [nos[n.get("ref")] for n in w.iter("nd") if n.get("ref") in nos]
        if len(c) > 1: vias[w.get("id")] = (t, c)
    quadro = box(X0, Y0, X1, Y1)
    xy = lambda cs: [(x * k, y) for x, y in cs]
    # mar: a costa do OSM deixa a terra à esquerda; o mar fica a oeste da linha
    for t, c in vias.values():
        if t.get("natural") == "coastline":
            for parte in split(quadro, LineString(c)).geoms:
                if parte.centroid.x < LineString(c).interpolate(LineString(c).project(parte.centroid)).x:
                    ax.add_patch(Polygon(xy(parte.exterior.coords), fc="#DCEBF7", ec="none", zorder=0.1))
    area = {"beach": ("#FBF0D0", "none"), "wetland": ("#DDEFE3", "none"), "water": ("#DCEBF7", "none"),
            "park": ("#DCF5E3", "none"), "pitch": ("#CDEFD7", "#B7DFC2"), "playground": ("#DCF5E3", "none"),
            "parking": ("#EEEEEE", "none"), "construction": ("#EFEBE3", "none")}
    for t, c in vias.values():
        tipo = t.get("natural") or t.get("leisure") or t.get("amenity") or t.get("landuse")
        if c[0] == c[-1] and tipo in area:
            ax.add_patch(Polygon(xy(c), fc=area[tipo][0], ec=area[tipo][1], lw=0.5, zorder=0.2))
    for t, c in vias.values():
        if "building" in t and c[0] == c[-1]:
            ax.add_patch(Polygon(xy(c), fc="#E2E2E2", ec="#C9C9C9", lw=0.4, zorder=0.3))
    larg = {"primary": 7, "primary_link": 4, "secondary": 5, "tertiary": 4.2, "residential": 3,
            "unclassified": 3, "living_street": 3, "service": 1.6, "pedestrian": 2}
    for t, c in vias.values():
        h = t.get("highway")
        if h in larg and not (c[0] == c[-1] and t.get("area") == "yes"):
            cor = "#F6C177" if h.startswith("primary") else "#FFFFFF"
            ax.plot(*zip(*xy(c)), color="#C4C4C4", lw=larg[h] + 1.2, solid_capstyle="round", zorder=0.4)
            ax.plot(*zip(*xy(c)), color=cor, lw=larg[h], solid_capstyle="round", zorder=0.5)
        elif t.get("railway") in ("rail", "construction", "light_rail"):
            ax.plot(*zip(*xy(c)), color="#9CA3AF", lw=1.4, ls=(0, (4, 3)), zorder=0.6)
    halo = [pe.withStroke(linewidth=3, foreground="white")]
    rot = dict(fontsize=8, color="#6B7280", style="italic", ha="center", va="center", zorder=0.9, path_effects=halo)
    ax.text(-38.4810 * k, -12.8640, "Baía de\nTodos-os-Santos", **{**rot, "color": "#1D4ED8", "fontsize": 9})
    ax.text(-38.47786 * k, -12.8641, "Av. Suburbana", rotation=99, **{**rot, "color": "#92400E"})
    ax.text(-38.4772 * k, -12.8614, "PERIPERI", fontsize=10, fontweight="bold", color="#9CA3AF", ha="center",
            zorder=0.9, path_effects=halo)
    ax.set_facecolor("#F7F7F5")

if entorno: fundo(ax, entorno)
feats = sorted(d["features"], key=lambda f: ordem.index(f["properties"]["tipo"]) if f["properties"]["tipo"] in ordem else 99)
for f in feats:
    t = f["properties"]["tipo"]; g = f["geometry"]
    if t in cores:
        fc, ec = cores[t]
        for p in polys(g):
            xy = [(x * k, y) for x, y in p[0]]
            lw = 3.0 if t == "Limite da comunidade" else 0.8
            ls = "--" if t == "Limite da comunidade" else "-"
            ax.add_patch(Polygon(xy, closed=True, fc=fc, ec=ec, lw=lw, ls=ls, zorder=1 if t=="Limite da comunidade" else 2))
    elif g["type"] == "LineString":
        xs = [x * k for x, y in g["coordinates"]]; ys = [y for x, y in g["coordinates"]]
        ax.plot(xs, ys, color="#6B7280", lw=4, solid_capstyle="round", zorder=1.5)
    elif g["type"] == "Point":
        x, y = g["coordinates"]
        m = {"Ponto de descarte de lixo": ("v", "#78350F"), "Contêiner de reciclagem": ("s", "#16A34A"), "Ponto de retorno": ("o", "#6B7280")}[t]
        ax.plot(x * k, y, marker=m[0], color=m[1], ms=7, mec="white", mew=0.8, zorder=4)
lim = [f for f in d["features"] if f["properties"]["tipo"] == "Limite da comunidade"][0]
xs = [x * k for x, y in lim["geometry"]["coordinates"][0]]; ys = [y for x, y in lim["geometry"]["coordinates"][0]]
pad = 0.00025
if entorno:
    ax.set_xlim(X0 * k, X1 * k); ax.set_ylim(Y0, Y1)
else:
    ax.set_xlim(min(xs) - pad, max(xs) + pad); ax.set_ylim(min(ys) - pad, max(ys) + pad)
ax.set_aspect("equal")
m_por_grau = 111320
if entorno:
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values(): sp.set_color("#9CA3AF")
    esc, x0, y0 = 100, (X0 + 0.0004) * k, Y0 + 0.00035
    xn, yn, dn = (X1 - 0.0004) * k, Y1 - 0.0002, 0.00045
else:
    ax.axis("off")
    esc, x0, y0 = 50, min(xs), min(ys) - pad * 0.6
    xn, yn, dn = max(xs) + pad * 0.6, max(ys) + pad * 0.5, pad * 0.8
# escala
halo = [pe.withStroke(linewidth=3, foreground="white")]
ax.plot([x0, x0 + esc / m_por_grau], [y0, y0], color="#111827", lw=3, zorder=9)
ax.text(x0 + esc / 2 / m_por_grau, y0 + 0.00006, f"{esc} m", ha="center", fontsize=9, zorder=9, path_effects=halo)
# norte
ax.annotate("N", xy=(xn, yn), xytext=(xn, yn - dn), ha="center", fontsize=12, fontweight="bold", zorder=9,
            path_effects=halo, arrowprops=dict(arrowstyle="-|>", color="#111827"))
leg = [Line2D([0], [0], color="#C2410C", lw=2.5, ls="--", label="Limite da comunidade (≈ 2,26 ha)")]
for t in ["Prédio de apartamentos", "Prédio da escola", "Quadra esportiva", "Praça", "Parquinho", "Usina solar no telhado", "Quiosque", "Estacionamento"]:
    leg.append(Patch(fc=cores[t][0], ec=cores[t][1], label=t))
leg += [Line2D([0], [0], marker="s", color="w", mfc="#16A34A", ms=8, label="Contêiner de reciclagem"),
        Line2D([0], [0], marker="v", color="w", mfc="#78350F", ms=8, label="Ponto de descarte de lixo")]
if entorno:
    leg += [Line2D([0], [0], color="#F6C177", lw=5, label="Av. Suburbana"),
            Line2D([0], [0], color="#9CA3AF", lw=1.4, ls=(0, (4, 3)), label="VLT, Linha 3 (em obras)")]
ax.legend(handles=leg, loc="upper left", bbox_to_anchor=(1.0, 1.0), fontsize=8.5, frameon=False)
ax.set_title("Comunidade Guerreira Zeferina — Av. Suburbana, Salvador (BA)\nRetrato do OpenStreetMap em 27/11/2026: 61 itens, nenhuma árvore mapeada",
             fontsize=11, loc="left")
fig.text(0.01, 0.01, "Dados © colaboradores do OpenStreetMap (ODbL) — relação 12582832", fontsize=7, color="#6B7280")
plt.savefig(out, bbox_inches="tight", facecolor="white")
