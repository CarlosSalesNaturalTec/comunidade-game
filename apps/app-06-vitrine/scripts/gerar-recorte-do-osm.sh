#!/usr/bin/env bash
# Gera o recorte do OSM que serve de fundo ao mapa das Comunidades Virtuais
# (`RN-03-45`, design da change 2026-11-28-mapa-das-comunidades-virtuais).
#
# Recorta o município de Salvador do mapa-base Protomaps (derivado do OSM, ODbL)
# com `pmtiles extract`. Roda só na geração; em tempo de execução a vitrine lê
# apenas `public/mapa/salvador.pmtiles`, da própria origem. Atualizar o recorte
# é rodar este script e abrir PR — ato revisado.
#
# Requisito: a CLI `pmtiles` (github.com/protomaps/go-pmtiles/releases), um só
# executável, também para Windows. No Windows, o mesmo comando no PowerShell:
#   .\pmtiles.exe extract https://latest.protomaps.com/v4.pmtiles salvador.pmtiles `
#     --bbox=-38.71,-13.02,-38.30,-12.73 --maxzoom=15
#
# Uso: apps/app-06-vitrine/scripts/gerar-recorte-do-osm.sh [URL do mapa-base]
#   Sem argumento, usa a compilação mais recente. Para repetir uma compilação,
#   passe a datada: https://build.protomaps.com/AAAAMMDD.pmtiles
set -euo pipefail

MAPA_BASE="${1:-https://latest.protomaps.com/v4.pmtiles}"
# Envoltório do município de Salvador, ilhas incluídas: oeste,sul,leste,norte.
ENVOLTORIO="-38.71,-13.02,-38.30,-12.73"

RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
SAIDA="$RAIZ/public/mapa/salvador.pmtiles"
mkdir -p "$(dirname "$SAIDA")"

pmtiles extract "$MAPA_BASE" "$SAIDA" --bbox="$ENVOLTORIO" --maxzoom=15
pmtiles show "$SAIDA"
echo "Recorte gravado em $SAIDA ($(du -h "$SAIDA" | cut -f1))."
