import json, math, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from shapely.geometry import shape, mapping, box
src, ssa_src, bay_src, out = sys.argv[1:5]
d = json.load(open(src))
bay = shape(json.load(open(bay_src))["features"][0]["geometry"])
ssa_land = shape(json.load(open(ssa_src))["features"][0]["geometry"]).difference(bay).difference(box(-38.65, -13.03, -38.535, -12.995))
for f in d["features"]:
    g = shape(f["geometry"]).buffer(0)
    if f["properties"]["name"] == "Salvador": g = ssa_land
    elif g.intersects(bay): g = g.difference(bay)
    f["geometry"] = mapping(g)
k = math.cos(math.radians(-12.95))
def polys(g):
    if g["type"] == "Polygon": return [g["coordinates"]]
    if g["type"] == "MultiPolygon": return g["coordinates"]
    return [c for gg in g.get("geometries", []) for c in polys(gg)]
def area(ring):
    R=6371008.8; xy=[(math.radians(x)*R*k, math.radians(y)*R) for x,y in ring]
    return abs(sum(xy[i][0]*xy[i+1][1]-xy[i+1][0]*xy[i][1] for i in range(len(xy)-1)))/2
ssa = [f for f in d["features"] if f["properties"]["name"] == "Salvador"][0]
print("area km2", sum(area(p[0]) - sum(area(h) for h in p[1:]) for p in polys(ssa["geometry"]))/1e6)
fig, ax = plt.subplots(figsize=(9, 9), dpi=200)
ax.set_facecolor("#DCEBF7")
viz = {"Lauro de Freitas","Simões Filho","Candeias","Camaçari","Madre de Deus","São Francisco do Conde","Vera Cruz","Itaparica","Salinas da Margarida","Saubara","Santo Amaro","Dias d'Ávila","São Sebastião do Passé","Mata de São João"}
for f in d["features"]:
    n = f["properties"]["name"]
    for p in polys(f["geometry"]):
        xy = [(x*k, y) for x, y in p[0]]
        if n == "Salvador":
            ax.add_patch(Polygon(xy, fc="#FDE7C8", ec="#C2410C", lw=1.6, zorder=3))
        else:
            ax.add_patch(Polygon(xy, fc="#F3F4F6", ec="#9CA3AF", lw=0.6, zorder=2))
for n, (x, y) in {"Lauro de Freitas": (-38.33, -12.86), "Simões Filho": (-38.40, -12.74), "Candeias": (-38.52, -12.66),
                  "Vera Cruz\n(Ilha de Itaparica)": (-38.68, -12.98), "Baía de\nTodos-os-Santos": (-38.62, -12.85),
                  "Oceano Atlântico": (-38.36, -13.03)}.items():
    water = "Baía" in n or "Oceano" in n
    ax.text(x*k, y, n, ha="center", va="center", fontsize=9 if water else 8.5, color="#1D4ED8" if water else "#4B5563",
            style="italic" if water else "normal", zorder=5)
ax.text(-38.43*k, -12.945, "SALVADOR", ha="center", fontsize=15, fontweight="bold", color="#9A3412", zorder=5)
for n,(x,y) in {"Ilha dos Frades": (-38.635,-12.835), "Ilha de Maré": (-38.525,-12.835)}.items():
    ax.text(x*k, y, n, ha="center", fontsize=8, color="#9A3412", style="italic", zorder=5)
cx, cy = -38.47947, -12.86184
ax.plot(cx*k, cy, marker="o", ms=26, mfc="#DC2626", mec="white", mew=0, alpha=0.18, zorder=6)
ax.plot(cx*k, cy, marker="o", ms=11, mfc="#DC2626", mec="white", mew=2, zorder=7)
ax.annotate("Comunidade Guerreira Zeferina\nAv. Suburbana · ≈ 2,26 ha", xy=(cx*k, cy), xytext=((cx-0.13)*k, cy-0.06),
            fontsize=10, fontweight="bold", color="#111827", ha="center", zorder=8,
            bbox=dict(boxstyle="round,pad=0.4", fc="white", ec="#DC2626", lw=1),
            arrowprops=dict(arrowstyle="-", color="#DC2626", lw=1.4))
ax.set_xlim(-38.75*k, -38.28*k); ax.set_ylim(-13.06, -12.64)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
for s in ax.spines.values(): s.set_color("#9CA3AF")
# escala 5 km
x0, y0 = -38.73*k, -13.045
ax.plot([x0, x0 + 5000/111320], [y0, y0], color="#111827", lw=3, zorder=9)
ax.text(x0 + 2500/111320, y0 + 0.005, "5 km", ha="center", fontsize=9, zorder=9)
ax.annotate("N", xy=(-38.30*k, -12.66), xytext=(-38.30*k, -12.69), ha="center", fontsize=12, fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color="#111827"))
# inset Bahia
ins = fig.add_axes([0.135, 0.66, 0.18, 0.18]); ins.set_facecolor("white")
for f in d["features"]:
    for p in polys(f["geometry"]):
        ins.add_patch(Polygon([(x*k, y) for x, y in p[0]], fc="#DC2626" if f["properties"]["name"]=="Salvador" else "#E5E7EB",
                              ec="none" if f["properties"]["name"]!="Salvador" else "#DC2626", lw=1.5))
ins.set_xlim(-46.7*k, -37.2*k); ins.set_ylim(-18.5, -8.4); ins.set_aspect("equal")
ins.set_xticks([]); ins.set_yticks([]); ins.set_title("Bahia", fontsize=8, pad=2)
for s in ins.spines.values(): s.set_color("#9CA3AF")
ax.set_title("Localização da Comunidade Guerreira Zeferina em Salvador (BA)", fontsize=12, loc="left")
fig.text(0.13, 0.085, "Limites: IBGE (via geodata-br) e © colaboradores do OpenStreetMap (ODbL). Área em terra de Salvador: ≈ 306 km².", fontsize=7, color="#6B7280")
plt.savefig(out, bbox_inches="tight", facecolor="white")
