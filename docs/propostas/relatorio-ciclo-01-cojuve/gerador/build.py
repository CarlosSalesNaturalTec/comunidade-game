import re, sys, pathlib, markdown
R = pathlib.Path("/home/user/comunidade-game")
D = R / "propostas/relatorio-ciclo-01-cojuve"
OUT = pathlib.Path(sys.argv[1])
md = (D / "relatorio-ciclo-01.md").read_text()
body = md[md.index("## 1. Resumo"):]
body = re.sub(r"^---\s*$", "", body, flags=re.M)
html = markdown.markdown(body, extensions=["tables", "sane_lists"])
html = html.replace('src="img/', f'src="file://{D}/img/')
# figuras
html = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)" /></p>', r'<figure><img src="\2" alt="\1"></figure>', html)
html = re.sub(r"<p><strong>(Mapa \d[^<]*)</strong></p>", r'<h4 class="fig-title">\1</h4>', html)
# blockquote -> destaque
html = html.replace("<blockquote>", '<blockquote class="callout">')
html = re.sub(r"<p><strong>(A leitura que importa:|O efeito multiplicador:|Referência de custo:|Já apoiam o projeto:)</strong>",
              r'<p class="destaque"><strong>\1</strong>', html)
# ODS
ods = {"2": "#DDA63A", "4": "#C5192D", "5": "#FF3A21", "7": "#FCC30B", "9": "#FD6925", "10": "#DD1367",
       "11": "#FD9D24", "12": "#BF8B2E", "13": "#3F7E44", "17": "#19486A"}
def odsrep(m):
    n, nome = m.group(1), m.group(2)
    return f'<td><div class="ods"><span class="ods-n" style="background:{ods[n]}">{n}</span><span class="ods-nome">{nome}</span></div></td>'
html = re.sub(r"<td><strong>(\d+) — ([^<]+)</strong></td>", odsrep, html)
# seções: numerar h2
html = re.sub(r"<h2>(\d+)\. ([^<]+)</h2>", r'<h2 id="s\1"><span class="num">\1</span>\2</h2>', html)
# tabela de ODS e outras: classe pela primeira coluna
css = (pathlib.Path(__file__).parent / "estilo.css").read_text().replace("{{FONTES}}", str(R / "comum/fontes"))
logo = (R / "comum/marca/marca-empilhada.svg").read_text()
logo_h = (R / "comum/marca/marca-horizontal.svg").read_text()
capa = f"""
<section class="capa">
  <div class="capa-topo">{logo_h}</div>
  <div class="capa-miolo">
    <p class="sobretitulo">Relatório do Ciclo 1 · 2026</p>
    <h1>Jovens da periferia<br>produzindo tecnologia<br>e dados do território</h1>
    <p class="subtitulo">Tecnologia, educação e dados produzidos pela própria comunidade —
    resultados do Ciclo 1 na Comunidade Guerreira Zeferina e proposta de apoio para 2027.</p>
    <div class="kpis">
      <div class="kpi"><b>257</b><span>famílias na comunidade</span></div>
      <div class="kpi"><b>770–1.030</b><span>habitantes estimados</span></div>
      <div class="kpi"><b>2,26 ha</b><span>território mapeado</span></div>
      <div class="kpi"><b>6–16</b><span>anos, faixa atendida</span></div>
    </div>
  </div>
  <dl class="capa-ficha">
    <dt>Destinatário</dt><dd>Sr. Nivaldo Millet — COJUVE, Coordenação Geral de Políticas Públicas para a Juventude do Estado da Bahia</dd>
    <dt>Proponente</dt><dd>Comunidade Game — Carlos Sales, idealizador e Mestre fundador</dd>
    <dt>Território</dt><dd>Comunidade Guerreira Zeferina — Av. Suburbana, Salvador (BA)</dd>
    <dt>Período</dt><dd>Ciclo 1: agosto a dezembro de 2026</dd>
    <dt>Data</dt><dd>novembro de 2026</dd>
  </dl>
  <div class="capa-faixa"></div>
</section>"""
doc = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Comunidade Game — Relatório do Ciclo 1</title><style>{css}</style></head>
<body>{capa if 'capa' in sys.argv else ''}<main>{'' if 'capa' in sys.argv else html}</main></body></html>"""
OUT.write_text(doc)
