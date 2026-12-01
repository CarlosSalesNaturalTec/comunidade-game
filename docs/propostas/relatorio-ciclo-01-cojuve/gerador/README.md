# Gerador do relatório em PDF

Scripts que produzem `../relatorio-ciclo-01.pdf` a partir de `../relatorio-ciclo-01.md` e
os mapas de `../img/`. Precisam de Python com `markdown`, `pypdf`, `reportlab`, `matplotlib`
e `shapely`, e de Node com Playwright.

```bash
python build.py /tmp/capa.html capa
python build.py /tmp/miolo.html
node render.js /tmp/capa.html /tmp/miolo.html /tmp/capa.pdf /tmp/miolo.pdf
python numera.py /tmp/capa.pdf /tmp/miolo.pdf ../relatorio-ciclo-01.pdf
```

Mapas: `mapa2.py <geojson do OSM> <saída.png> [entorno.osm]` usa o retrato de
`docs/materiais/ciclo-01-guerreira-zeferina/` e, no fundo, o bairro em volta (mar, ruas, prédios,
Av. Suburbana e VLT), baixado da API do OpenStreetMap:

```bash
curl -o entorno.osm "https://api.openstreetmap.org/api/0.6/map?bbox=-38.4870,-12.8680,-38.4720,-12.8560"
```

`mapa1.py <municípios BA> <Salvador OSM>
<Baía OSM> <saída.png>` usa a malha do IBGE (geodata-br) e os contornos do OpenStreetMap
(Nominatim).
