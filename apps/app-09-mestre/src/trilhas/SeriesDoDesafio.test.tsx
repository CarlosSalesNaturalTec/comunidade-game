import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { ErroDaApi } from "comum/api";
import type { SessaoAberta } from "comum/autenticacao";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import type { SerieDoDesafio } from "./api";
import * as trilhasApi from "./api";
import { CERTIFICADO_RAIZ_DO_NUCLEO } from "./configDoSensor";
import { SeriesDoDesafio } from "./SeriesDoDesafio";

const SESSAO_DE_MESTRE: SessaoAberta = {
  token: "token-do-mestre",
  papel: "mestre",
  permissoes: {},
  persona_id: "mestre-1",
};

const SEGREDO = "segredo-que-so-vai-no-arquivo";

vi.mock("../api/configuracao", () => ({
  CHAVE_DO_SENSOR: "cg_homologacao_chave-do-sensor",
  URL_DO_NUCLEO: "https://comunidade-game-api.web.app/",
}));

vi.mock("comum/autenticacao", async () => {
  const real =
    await vi.importActual<typeof import("comum/autenticacao")>("comum/autenticacao");
  return { ...real, useSessao: vi.fn() };
});

import { useSessao } from "comum/autenticacao";

function configurarSessao() {
  vi.mocked(useSessao).mockReturnValue({
    sessao: SESSAO_DE_MESTRE,
    restaurando: false,
    entrando: false,
    erroDeEntrada: null,
    entrarComGoogle: vi.fn(),
    entrarComToken: vi.fn(),
    sair: vi.fn(),
    tratarRecusaDeSessao: vi.fn(),
    entrarComCredencial: vi.fn(),
    trocaDeSenhaPendente: false,
    trocandoSenha: false,
    erroDeTrocaDeSenha: null,
    trocarSenhaProvisoria: vi.fn(),
  });
}

function serie(parcial: Partial<SerieDoDesafio>): SerieDoDesafio {
  return {
    id: "serie-1",
    nick_do_coletor: "zeferina",
    local_id: "local-1",
    rotulo_do_local: "Praça",
    estado: "ativa",
    aberta_em: "2026-11-30T10:00:00-03:00",
    tem_credencial_ativa: false,
    ...parcial,
  };
}

// O arquivo baixado: o Blob entregue a `URL.createObjectURL`.
let arquivosBaixados: Blob[] = [];

beforeEach(() => {
  configurarSessao();
  arquivosBaixados = [];
  URL.createObjectURL = vi.fn((arquivo: Blob) => {
    arquivosBaixados.push(arquivo);
    return "blob:config";
  }) as typeof URL.createObjectURL;
  URL.revokeObjectURL = vi.fn();
  vi.spyOn(HTMLAnchorElement.prototype, "click").mockImplementation(() => {});
});

afterEach(() => {
  vi.restoreAllMocks();
});

async function abrirSeries(series: SerieDoDesafio[]) {
  vi.spyOn(trilhasApi, "consultarSeriesDoDesafio").mockResolvedValue(series);
  render(<SeriesDoDesafio idDaTrilha="trilha-1" idDoDesafio="desafio-1" unidade="°C" />);
  const usuario = userEvent.setup();
  await usuario.click(screen.getByRole("button", { name: /ver séries e sensores/i }));
  return usuario;
}

async function emitirNaPrimeira(usuario: ReturnType<typeof userEvent.setup>) {
  vi.spyOn(trilhasApi, "emitirCredencialDoSensor").mockResolvedValue({
    id: "credencial-1",
    identificador: "sensor-01",
    segredo: SEGREDO,
  });
  await usuario.click(screen.getByRole("button", { name: /emitir credencial do sensor/i }));
  await usuario.click(screen.getByRole("button", { name: /emitir e gerar config\.h/i }));
  await screen.findByRole("button", { name: /baixar config\.h/i });
}

describe("Séries do desafio e credencial do sensor", () => {
  it("lista as séries com nick, local e estado", async () => {
    await abrirSeries([
      serie({}),
      serie({ id: "serie-2", nick_do_coletor: "dandara", estado: "interrompida" }),
    ]);

    expect(trilhasApi.consultarSeriesDoDesafio).toHaveBeenCalledWith(
      "desafio-1",
      "token-do-mestre",
    );
    expect(screen.getByText(/zeferina · Praça · Ativa/)).toBeInTheDocument();
    expect(screen.getByText(/dandara · Praça · Interrompida/)).toBeInTheDocument();
  });

  it("diz quando o desafio ainda não tem série", async () => {
    await abrirSeries([]);

    expect(screen.getByText(/nenhum guerreiro\(a\) abriu série/i)).toBeInTheDocument();
  });

  it("série com sensor ativo não oferece nova emissão", async () => {
    await abrirSeries([serie({ tem_credencial_ativa: true })]);

    expect(screen.getByText(/sensor ativo/i)).toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: /emitir credencial do sensor/i }),
    ).not.toBeInTheDocument();
  });

  it("emite com a série, o identificador sugerido e a trilha", async () => {
    const usuario = await abrirSeries([serie({})]);
    await emitirNaPrimeira(usuario);

    expect(trilhasApi.emitirCredencialDoSensor).toHaveBeenCalledWith(
      { serie_de_coleta_id: "serie-1", identificador: "sensor-01", trilha_id: "trilha-1" },
      "token-do-mestre",
    );
  });

  it("não envia com o identificador vazio", async () => {
    const usuario = await abrirSeries([serie({})]);
    vi.spyOn(trilhasApi, "emitirCredencialDoSensor");

    await usuario.click(screen.getByRole("button", { name: /emitir credencial do sensor/i }));
    await usuario.clear(screen.getByLabelText(/identificador do aparelho/i));
    await usuario.click(screen.getByRole("button", { name: /emitir e gerar config\.h/i }));

    expect(trilhasApi.emitirCredencialDoSensor).not.toHaveBeenCalled();
    expect(screen.getByText(/informe o identificador do aparelho/i)).toBeInTheDocument();
  });

  it("o config.h sai preenchido, com o Wi-Fi em branco", async () => {
    const usuario = await abrirSeries([serie({})]);
    await emitirNaPrimeira(usuario);
    await usuario.click(screen.getByRole("button", { name: /baixar config\.h/i }));

    expect(arquivosBaixados).toHaveLength(1);
    const texto = await arquivosBaixados[0].text();
    expect(texto).toContain('#define WIFI_NOME   ""');
    expect(texto).toContain('#define WIFI_SENHA  ""');
    expect(texto).toContain(
      '#define URL_DA_API                "https://comunidade-game-api.web.app"',
    );
    expect(texto).toContain(
      '#define CHAVE_DA_APLICACAO        "cg_homologacao_chave-do-sensor"',
    );
    expect(texto).toContain(`#define CREDENCIAL_DO_DISPOSITIVO "sensor-01.${SEGREDO}"`);
    expect(texto).toContain('#define SERIE_DE_COLETA_ID        "serie-1"');
    expect(texto).toContain('#define UNIDADE                   "°C"');
    expect(texto).toContain(CERTIFICADO_RAIZ_DO_NUCLEO);
    expect(CERTIFICADO_RAIZ_DO_NUCLEO.match(/BEGIN CERTIFICATE/g)).toHaveLength(2);
  });

  it("o segredo nunca aparece na tela, e fechada a entrega o arquivo não volta", async () => {
    const usuario = await abrirSeries([serie({})]);
    await emitirNaPrimeira(usuario);

    expect(document.body.textContent).not.toContain(SEGREDO);

    await usuario.click(screen.getByRole("button", { name: /concluir/i }));

    expect(
      screen.queryByRole("button", { name: /baixar config\.h/i }),
    ).not.toBeInTheDocument();
    expect(screen.getByText(/sensor ativo/i)).toBeInTheDocument();
    expect(document.body.textContent).not.toContain(SEGREDO);
  });

  it("mostra a recusa do núcleo na linguagem dele", async () => {
    const usuario = await abrirSeries([serie({})]);
    vi.spyOn(trilhasApi, "emitirCredencialDoSensor").mockRejectedValue(
      new ErroDaApi(409, {
        codigo: "credencial_de_dispositivo_ja_ativa",
        mensagem: "Esta série já tem uma credencial de dispositivo ativa.",
      }),
    );

    await usuario.click(screen.getByRole("button", { name: /emitir credencial do sensor/i }));
    await usuario.click(screen.getByRole("button", { name: /emitir e gerar config\.h/i }));

    await waitFor(() =>
      expect(
        screen.getByText(/já tem uma credencial de dispositivo ativa/i),
      ).toBeInTheDocument(),
    );
  });
});
