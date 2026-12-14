import { fireEvent, render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { ErroDaApi } from "comum/api";
import type { SessaoAberta } from "comum/autenticacao";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { TelaDeAutoria } from "../autoria/TelaDeAutoria";
import * as perfilApi from "../perfil/api";
import type { PoderDoCatalogo } from "../poderes/api";
import * as poderesApi from "../poderes/api";
import * as recompensasApi from "../recompensas/api";
import * as recursosApi from "../recursos/api";
import type { AulaDaTurma, MinhasTurmas } from "../turmas/api";
import * as turmasApi from "../turmas/api";
import type {
  AtividadeDaMissao,
  BibliografiaDaMissao,
  ConteudoDaMissao,
  CulminanciaDaTrilha,
  DesafioDeColetaDaMissao,
  EtiquetaOds,
  MissaoDaTrilha,
  TipoDeColeta,
  TrilhaDoMestre,
} from "./api";
import * as trilhasApi from "./api";

vi.mock("comum/autenticacao", async () => {
  const real =
    await vi.importActual<typeof import("comum/autenticacao")>("comum/autenticacao");
  return {
    ...real,
    useSessao: vi.fn(),
  };
});

vi.mock("../direitos/ContextoDeDireitos", async () => {
  const real = await vi.importActual<typeof import("../direitos/ContextoDeDireitos")>(
    "../direitos/ContextoDeDireitos",
  );
  return { ...real, useDireitos: () => ({ irParaDireitos: vi.fn() }) };
});

import { useSessao } from "comum/autenticacao";

const SESSAO_DE_MESTRE: SessaoAberta = {
  token: "token-do-mestre",
  papel: "mestre",
  permissoes: {},
  persona_id: "mestre-1",
};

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

function poder(sobrescreve: Partial<PoderDoCatalogo> = {}): PoderDoCatalogo {
  return {
    id: "poder-guerreiro",
    nome: "Robô Educa",
    descricao: "Poder de tecnologia.",
    natureza: "de_guerreiro",
    vigencia: "vigente",
    papel: null,
    ativo: true,
    ...sobrescreve,
  };
}

function poderSustentador(): PoderDoCatalogo {
  return poder({
    id: "poder-sustentador",
    nome: "Poder Sustentador",
    natureza: "derivado_do_aporte",
  });
}

function atividade(sobrescreve: Partial<AtividadeDaMissao> = {}): AtividadeDaMissao {
  return {
    id: "atividade-1",
    missao_id: "missao-1",
    titulo: "Montagem do robô",
    descricao: null,
    modalidade: "individual",
    formato: "presencial",
    natureza: "construcao",
    producao_esperada: "Construir o próprio robô.",
    aula_id: null,
    ...sobrescreve,
  };
}

function missao(sobrescreve: Partial<MissaoDaTrilha> = {}): MissaoDaTrilha {
  return {
    id: "missao-1",
    trilha_id: "trilha-1",
    titulo: "Primeira missão",
    posicao: 1,
    nivel_de_dificuldade: 1,
    obrigatoria: true,
    e_sondagem: false,
    etapa_do_ciclo: "abertura",
    cadencia_de_retomada: null,
    materiais: [],
    atividades: [],
    etiquetas_ods: [],
    ...sobrescreve,
  };
}

// A atividade da missão marcada como prático: o título é o enunciado que o
// Guerreiro(a) lê (`RF-09-155`).
const ATIVIDADE_DO_PRATICO = atividade({ titulo: "Monte o robô e mostre ao Mestre." });

function trilha(sobrescreve: Partial<TrilhaDoMestre> = {}): TrilhaDoMestre {
  return {
    id: "trilha-1",
    nome: "Robô Educa",
    objetivo: "Construir o próprio robô.",
    area_do_conhecimento: "Programação e Robótica",
    poder_id: "poder-guerreiro",
    situacao: "rascunho",
    motivo_da_situacao: null,
    etiquetas_ods: [],
    cobertura_ods: { objetivos: [], ciclo: "Ciclo 01" },
    missoes: [],
    culminancia: null,
    ...sobrescreve,
  };
}

function culminancia(sobrescreve: Partial<CulminanciaDaTrilha> = {}): CulminanciaDaTrilha {
  return {
    id: "culminancia-1",
    trilha_id: "trilha-1",
    descricao: "Um robô que resolve um problema da comunidade.",
    modalidade: "individual",
    criterio_de_validacao: "O robô precisa funcionar.",
    ...sobrescreve,
  };
}

function conteudo(sobrescreve: Partial<ConteudoDaMissao> = {}): ConteudoDaMissao {
  return {
    id: "conteudo-1",
    missao_id: "missao-1",
    ordem: 1,
    tipo: "texto",
    corpo: "Texto da missão.",
    endereco: null,
    referencia: null,
    tamanho: null,
    autoria: "propria",
    fonte: null,
    ...sobrescreve,
  };
}

function aula(sobrescreve: Partial<AulaDaTurma> = {}): AulaDaTurma {
  return {
    id: "aula-1",
    comunidade_virtual_id: "comunidade-1",
    ponto_de_apoio_id: "ponto-1",
    inicio_em: "2026-08-01T10:00:00-03:00",
    fim_em: "2026-08-01T12:00:00-03:00",
    situacao: "confirmada",
    cancelamento_motivo: null,
    recursos_faltantes: [],
    ...sobrescreve,
  };
}

function minhasTurmas(sobrescreve: Partial<MinhasTurmas> = {}): MinhasTurmas {
  return {
    itens: [],
    proximo_cursor: null,
    atividades_presenciais: [],
    atividades_on_line: [],
    ...sobrescreve,
  };
}

function bibliografia(sobrescreve: Partial<BibliografiaDaMissao> = {}): BibliografiaDaMissao {
  return {
    id: "bibliografia-1",
    missao_id: "missao-1",
    titulo: "Robótica Educativa",
    capitulo: "Capítulo 3",
    item_patrimonial_id: null,
    disponivel: null,
    apoiador_nome: null,
    ...sobrescreve,
  };
}

function tipoDeColeta(sobrescreve: Partial<TipoDeColeta> = {}): TipoDeColeta {
  return {
    id: "tipo-1",
    nome: "Temperatura",
    forma_de_registro: "numero",
    unidade: "°C",
    faixa_minima: -10,
    faixa_maxima: 55,
    ativo: true,
    ...sobrescreve,
  };
}

function desafioDeColeta(
  sobrescreve: Partial<DesafioDeColetaDaMissao> = {},
): DesafioDeColetaDaMissao {
  return {
    id: "desafio-1",
    tipo_de_coleta_id: "tipo-1",
    cadencia: "semanal",
    vigencia_inicio: "2026-01-01T00:00:00-03:00",
    vigencia_fim: "2026-12-31T00:00:00-03:00",
    granularidade_exigida: "rua",
    registros_que_pontuam_por_periodo: 1,
    ...sobrescreve,
  };
}

// Todo teste que não é do desafio de coleta carrega a tela sem se importar
// com o catálogo — o padrão evita repetir este mock em cada `it`.
beforeEach(() => {
  vi.spyOn(trilhasApi, "listarTiposDeColeta").mockResolvedValue([]);
  vi.spyOn(recursosApi, "listarTiposDeRecurso").mockResolvedValue([]);
  // O crédito da pré-visualização é o nick do Mestre em sessão; sem nick
  // declarado, a tela cai no texto de reserva (`RF-09-25`).
  vi.spyOn(perfilApi, "lerIdentidade").mockResolvedValue({ nick: null, avatar: null });
});

afterEach(() => {
  vi.restoreAllMocks();
});

describe("criação de trilha (RF-09-01)", () => {
  it("Mestre cria a trilha", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValueOnce([]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [poder()],
      proximo_cursor: null,
    });
    const criarTrilhaEspiado = vi.spyOn(trilhasApi, "criarTrilha").mockResolvedValue({
      id: "trilha-nova",
      nome: "Robô Educa",
      objetivo: "Construir o próprio robô.",
      area_do_conhecimento: "Programação e Robótica",
      poder_id: "poder-guerreiro",
      situacao: "rascunho",
      motivo_da_situacao: null,
      etiquetas_ods: [],
      cobertura_ods: { objetivos: [], ciclo: "Ciclo 01" },
    });
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValueOnce([trilha()]);

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();

    await usuario.click(await screen.findByRole("button", { name: /nova trilha/i }));
    await usuario.type(screen.getByLabelText(/^nome$/i), "Robô Educa");
    await usuario.type(screen.getByLabelText(/objetivo/i), "Construir o próprio robô.");
    await usuario.type(
      screen.getByLabelText(/área do conhecimento/i),
      "Programação e Robótica",
    );
    await usuario.selectOptions(screen.getByLabelText(/^poder$/i), "poder-guerreiro");
    await usuario.click(screen.getByRole("button", { name: /criar trilha/i }));

    await waitFor(() => expect(criarTrilhaEspiado).toHaveBeenCalled());
    expect(await screen.findByText("Robô Educa")).toBeInTheDocument();
  });

  it("campo obrigatório em falta é apontado no próprio campo", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [poder()],
      proximo_cursor: null,
    });
    const criarTrilhaEspiado = vi.spyOn(trilhasApi, "criarTrilha");

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();

    await usuario.click(await screen.findByRole("button", { name: /nova trilha/i }));
    await usuario.click(screen.getByRole("button", { name: /criar trilha/i }));

    expect(await screen.findByRole("alert")).toHaveTextContent(/nome/i);
    expect(criarTrilhaEspiado).not.toHaveBeenCalled();
  });

  it("o seletor não oferece o Poder Sustentador", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [poder(), poderSustentador()],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByRole("button", { name: /nova trilha/i }));

    const seletor = screen.getByLabelText(/^poder$/i);
    expect(within(seletor).getByText("Robô Educa")).toBeInTheDocument();
    expect(within(seletor).queryByText("Poder Sustentador")).not.toBeInTheDocument();
  });
});

describe("lista das trilhas do Mestre (RF-09-04)", () => {
  it("o rascunho do Mestre aparece na lista, com poder, área e situação", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [poder()],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);

    expect(await screen.findByText("Robô Educa")).toBeInTheDocument();
    expect(screen.getByText(/rascunho/i)).toBeInTheDocument();
    expect(screen.getByText(/programação e robótica/i)).toBeInTheDocument();
  });

  it("rascunho alheio nunca chega à lista, porque a rota já filtra por autoria", async () => {
    configurarSessao();
    // `GET /trilhas/minhas` só devolve as trilhas do Mestre em sessão — o
    // teste confirma que a tela apresenta exatamente o que a rota devolveu.
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);

    expect(await screen.findByText(/nenhuma trilha criada/i)).toBeInTheDocument();
  });
});

describe("autoria de missão (RF-09-02, RF-09-03, RF-09-80)", () => {
  it("Mestre acrescenta missão à trilha", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [poder()],
      proximo_cursor: null,
    });
    const criarMissaoEspiado = vi
      .spyOn(trilhasApi, "criarMissao")
      .mockResolvedValue(missao({ titulo: "Sondagem inicial", posicao: 1 }));

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();

    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByRole("button", { name: /nova missão/i }));
    await usuario.type(screen.getByLabelText(/título/i), "Sondagem inicial");
    await usuario.selectOptions(screen.getByLabelText(/obrigatoriedade/i), "sim");
    await usuario.click(screen.getByRole("button", { name: /acrescentar missão/i }));

    await waitFor(() => expect(criarMissaoEspiado).toHaveBeenCalled());
    expect(await screen.findByText("Sondagem inicial")).toBeInTheDocument();
  });

  it("obrigatoriedade em falta é apontada no próprio campo", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const criarMissaoEspiado = vi.spyOn(trilhasApi, "criarMissao");

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();

    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByRole("button", { name: /nova missão/i }));
    await usuario.type(screen.getByLabelText(/título/i), "Missão sem obrigatoriedade");
    await usuario.click(screen.getByRole("button", { name: /acrescentar missão/i }));

    expect(await screen.findByRole("alert")).toHaveTextContent(/obrigatória ou opcional/i);
    expect(criarMissaoEspiado).not.toHaveBeenCalled();
  });

  it("as missões aparecem na ordem da posição", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        missoes: [
          missao({ id: "missao-2", titulo: "Segunda missão", posicao: 2 }),
          missao({ id: "missao-1", titulo: "Primeira missão", posicao: 1 }),
        ],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));

    const itens = await screen.findAllByRole("listitem");
    const titulos = itens.map((item) => item.textContent ?? "");
    const posicaoDaPrimeira = titulos.findIndex((texto) => texto.includes("Primeira missão"));
    const posicaoDaSegunda = titulos.findIndex((texto) => texto.includes("Segunda missão"));
    expect(posicaoDaPrimeira).toBeLessThan(posicaoDaSegunda);
  });

  it("as missões aparecem separadas pela etapa do ciclo, e etapa sem missão continua visível", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        missoes: [
          missao({ id: "missao-1", titulo: "Missão de abertura", posicao: 1 }),
          missao({
            id: "missao-2",
            titulo: "Missão de marcos",
            posicao: 1,
            etapa_do_ciclo: "marcos",
          }),
        ],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));

    expect(await screen.findByText("Missão de abertura")).toBeInTheDocument();
    expect(screen.queryByText("Missão de marcos")).not.toBeInTheDocument();

    await usuario.click(screen.getByRole("button", { name: /^marcos/i }));
    expect(await screen.findByText("Missão de marcos")).toBeInTheDocument();
    expect(screen.queryByText("Missão de abertura")).not.toBeInTheDocument();

    await usuario.click(screen.getByRole("button", { name: /^fechamento/i }));
    expect(await screen.findByText(/nenhuma missão acrescentada ainda/i)).toBeInTheDocument();
  });

  it("a nova missão nasce na etapa que o Mestre está lendo", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));

    await usuario.click(screen.getByRole("button", { name: /^marcos/i }));
    await usuario.click(await screen.findByRole("button", { name: /nova missão/i }));

    expect(screen.getByLabelText(/etapa do ciclo/i)).toHaveValue("marcos");
  });
});

describe("missão de sondagem (RF-09-81)", () => {
  async function abrirFormularioDeMissao() {
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByRole("button", { name: /nova missão/i }));
    return usuario;
  }

  it("sondagem na primeira posição é aceita e distinguida das demais", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "criarMissao").mockResolvedValue(
      missao({ titulo: "Missão de sondagem", e_sondagem: true }),
    );

    render(<TelaDeAutoria />);
    const usuario = await abrirFormularioDeMissao();
    await usuario.type(screen.getByLabelText(/título/i), "Missão de sondagem");
    await usuario.selectOptions(screen.getByLabelText(/obrigatoriedade/i), "sim");
    await usuario.click(screen.getByLabelText(/missão de sondagem/i));
    await usuario.click(screen.getByRole("button", { name: /acrescentar missão/i }));

    // A etiqueta da linha, não o rótulo do bloco recolhível, que passou a
    // se chamar "Sondagem" também (`RF-09-81`).
    const etiqueta = await screen.findByText("Sondagem", {
      selector: ".lista-de-missoes__sondagem",
    });
    expect(etiqueta).toBeInTheDocument();
  });

  it("segunda sondagem é recusada em linguagem simples, sem código de erro cru", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao({ e_sondagem: true })] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "criarMissao").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem: "Esta trilha já tem uma missão de sondagem.",
        campo: "e_sondagem",
      }),
    );

    render(<TelaDeAutoria />);
    const usuario = await abrirFormularioDeMissao();
    await usuario.type(screen.getByLabelText(/título/i), "Segunda sondagem");
    await usuario.selectOptions(screen.getByLabelText(/obrigatoriedade/i), "sim");
    await usuario.click(screen.getByLabelText(/missão de sondagem/i));
    await usuario.click(screen.getByRole("button", { name: /acrescentar missão/i }));

    const recusa = await screen.findByRole("alert");
    expect(recusa).toHaveTextContent(/já tem uma missão de sondagem/i);
    expect(recusa.textContent).not.toMatch(/erro_de_validacao/i);
  });

  it("sondagem fora da primeira posição é recusada em linguagem simples", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "criarMissao").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem: "A missão de sondagem ocupa a primeira posição da trilha.",
        campo: "e_sondagem",
      }),
    );

    render(<TelaDeAutoria />);
    const usuario = await abrirFormularioDeMissao();
    await usuario.type(screen.getByLabelText(/título/i), "Sondagem fora de posição");
    await usuario.selectOptions(screen.getByLabelText(/obrigatoriedade/i), "sim");
    await usuario.clear(screen.getByLabelText(/posição/i));
    await usuario.type(screen.getByLabelText(/posição/i), "2");
    await usuario.click(screen.getByLabelText(/missão de sondagem/i));
    await usuario.click(screen.getByRole("button", { name: /acrescentar missão/i }));

    const recusa = await screen.findByRole("alert");
    expect(recusa).toHaveTextContent(/primeira posição/i);
    expect(recusa.textContent).not.toMatch(/erro_de_validacao/i);
  });

  it("trilha em rascunho existe sem sondagem, sem cobrar a marcação", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao({ e_sondagem: false })] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));

    expect(screen.queryByText(/^sondagem$/i)).not.toBeInTheDocument();
    expect(screen.queryByRole("alert")).not.toBeInTheDocument();
  });
});

describe("autoria de atividade (RF-09-69, RF-09-70)", () => {
  beforeEach(() => {
    vi.spyOn(turmasApi, "listarMinhasTurmas").mockResolvedValue(
      minhasTurmas({ itens: [aula()] }),
    );
  });

  async function abrirFormularioDeAtividade() {
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Atividades"));
    await usuario.click(await screen.findByRole("button", { name: /nova atividade/i }));
    return usuario;
  }

  it("Mestre cria a atividade da missão", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const criarAtividadeEspiado = vi
      .spyOn(trilhasApi, "criarAtividade")
      .mockResolvedValue(atividade());

    render(<TelaDeAutoria />);
    const usuario = await abrirFormularioDeAtividade();
    await usuario.type(screen.getByLabelText(/^título$/i), "Montagem do robô");
    await usuario.selectOptions(screen.getByLabelText(/modalidade/i), "individual");
    await usuario.selectOptions(screen.getByLabelText(/formato/i), "presencial");
    await usuario.type(screen.getByLabelText(/^natureza$/i), "construcao");
    await usuario.type(
      screen.getByLabelText(/produção esperada/i),
      "Construir o próprio robô.",
    );
    await usuario.click(screen.getByRole("button", { name: /acrescentar atividade/i }));

    await waitFor(() => expect(criarAtividadeEspiado).toHaveBeenCalled());
    expect(await screen.findByText(/montagem do robô/i)).toBeInTheDocument();
  });

  it("atividade sem modalidade é apontada no próprio campo", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const criarAtividadeEspiado = vi.spyOn(trilhasApi, "criarAtividade");

    render(<TelaDeAutoria />);
    const usuario = await abrirFormularioDeAtividade();
    await usuario.type(screen.getByLabelText(/^título$/i), "Atividade sem modalidade");
    await usuario.click(screen.getByRole("button", { name: /acrescentar atividade/i }));

    expect(await screen.findByRole("alert")).toHaveTextContent(/modalidade/i);
    expect(criarAtividadeEspiado).not.toHaveBeenCalled();
  });

  it("a natureza aceita valor novo, fora do vocabulário do Ciclo 01", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "criarAtividade").mockResolvedValue(
      atividade({ natureza: "expressao_artistica" }),
    );

    render(<TelaDeAutoria />);
    const usuario = await abrirFormularioDeAtividade();
    await usuario.type(screen.getByLabelText(/^título$/i), "Roda de capoeira");
    await usuario.selectOptions(screen.getByLabelText(/modalidade/i), "em_equipe");
    await usuario.selectOptions(screen.getByLabelText(/formato/i), "presencial");
    await usuario.type(screen.getByLabelText(/^natureza$/i), "expressao_artistica");
    await usuario.type(screen.getByLabelText(/produção esperada/i), "Executar a sequência.");
    await usuario.click(screen.getByRole("button", { name: /acrescentar atividade/i }));

    expect(await screen.findByText(/montagem do robô|roda de capoeira/i)).toBeInTheDocument();
  });
});

describe("aula do encontro na atividade (RF-09-69, RF-09-73)", () => {
  beforeEach(() => {
    vi.spyOn(turmasApi, "listarMinhasTurmas").mockResolvedValue(
      minhasTurmas({ itens: [aula()] }),
    );
  });

  async function abrirFormularioDeAtividade() {
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Atividades"));
    await usuario.click(await screen.findByRole("button", { name: /nova atividade/i }));
    return usuario;
  }

  it("a escolha da aula some ao trocar o formato para on-line", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = await abrirFormularioDeAtividade();
    await usuario.selectOptions(screen.getByLabelText(/formato/i), "presencial");

    expect(await screen.findByLabelText(/aula do encontro/i)).toBeInTheDocument();

    await usuario.selectOptions(screen.getByLabelText(/formato/i), "on_line_assincrona");

    expect(screen.queryByLabelText(/aula do encontro/i)).not.toBeInTheDocument();
  });

  it("a atividade presencial é enviada com a aula escolhida", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const criarAtividadeEspiado = vi
      .spyOn(trilhasApi, "criarAtividade")
      .mockResolvedValue(atividade({ aula_id: "aula-1" }));

    render(<TelaDeAutoria />);
    const usuario = await abrirFormularioDeAtividade();
    await usuario.type(screen.getByLabelText(/^título$/i), "Montagem do robô");
    await usuario.selectOptions(screen.getByLabelText(/modalidade/i), "individual");
    await usuario.selectOptions(screen.getByLabelText(/formato/i), "presencial");
    await usuario.type(screen.getByLabelText(/^natureza$/i), "construcao");
    await usuario.type(
      screen.getByLabelText(/produção esperada/i),
      "Construir o próprio robô.",
    );
    await usuario.selectOptions(await screen.findByLabelText(/aula do encontro/i), "aula-1");
    await usuario.click(screen.getByRole("button", { name: /acrescentar atividade/i }));

    await waitFor(() => expect(criarAtividadeEspiado).toHaveBeenCalled());
    const [, entrada] = criarAtividadeEspiado.mock.calls[0];
    expect(entrada.aula_id).toBe("aula-1");
  });

  it("a atividade sem aula escolhida é enviada sem o campo", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const criarAtividadeEspiado = vi
      .spyOn(trilhasApi, "criarAtividade")
      .mockResolvedValue(atividade());

    render(<TelaDeAutoria />);
    const usuario = await abrirFormularioDeAtividade();
    await usuario.type(screen.getByLabelText(/^título$/i), "Montagem do robô");
    await usuario.selectOptions(screen.getByLabelText(/modalidade/i), "individual");
    await usuario.selectOptions(screen.getByLabelText(/formato/i), "presencial");
    await usuario.type(screen.getByLabelText(/^natureza$/i), "construcao");
    await usuario.type(
      screen.getByLabelText(/produção esperada/i),
      "Construir o próprio robô.",
    );
    await usuario.click(screen.getByRole("button", { name: /acrescentar atividade/i }));

    await waitFor(() => expect(criarAtividadeEspiado).toHaveBeenCalled());
    const [, entrada] = criarAtividadeEspiado.mock.calls[0];
    expect(entrada.aula_id).toBeUndefined();
  });
});

describe("cadência de retomada da missão (RF-09-83, RF-09-101, RF-09-116)", () => {
  it("a missão sem cadência abre o campo com 2, 7 e 21 dias, sem gravar nada", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao({ cadencia_de_retomada: null })] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const declarar = vi.spyOn(trilhasApi, "declararCadenciaDeRetomada");

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Cadência de retomada"));

    expect(screen.getByLabelText(/cadência de retomada/i)).toHaveValue("2, 7, 21");
    expect(screen.getByText(/sem retomada declarada/i)).toBeInTheDocument();
    expect(declarar).not.toHaveBeenCalled();
  });

  it("a cadência gravada prevalece sobre a sugestão", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao({ cadencia_de_retomada: [3, 10] })] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Cadência de retomada"));

    expect(screen.getByLabelText(/cadência de retomada/i)).toHaveValue("3, 10");
  });

  it("Mestre declara a cadência e a tela a apresenta junto da missão", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "declararCadenciaDeRetomada").mockResolvedValue(
      missao({ cadencia_de_retomada: [2, 7, 21] }),
    );

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Cadência de retomada"));

    await usuario.clear(screen.getByLabelText(/cadência de retomada/i));
    await usuario.type(screen.getByLabelText(/cadência de retomada/i), "2, 7, 21");
    await usuario.click(screen.getByRole("button", { name: /declarar cadência/i }));

    expect(await screen.findByText(/retomada em 2, 7, 21 dias/i)).toBeInTheDocument();
    // O bloco que grava sozinho declara que gravou (documento 15 §6.2).
    expect(await screen.findByText(/salvo às/i)).toBeInTheDocument();
  });

  it("a cadência recusada pelo núcleo não deixa marca de gravação", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "declararCadenciaDeRetomada").mockRejectedValue(new Error("falhou"));

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Cadência de retomada"));

    await usuario.clear(screen.getByLabelText(/cadência de retomada/i));
    await usuario.type(screen.getByLabelText(/cadência de retomada/i), "2, 7, 21");
    await usuario.click(screen.getByRole("button", { name: /declarar cadência/i }));

    expect(
      await screen.findByText(/não foi possível declarar a cadência/i),
    ).toBeInTheDocument();
    expect(screen.queryByText(/salvo às/i)).not.toBeInTheDocument();
  });

  it("Mestre deixa a missão sem retomada", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao({ cadencia_de_retomada: [2, 7, 21] })] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "declararCadenciaDeRetomada").mockResolvedValue(
      missao({ cadencia_de_retomada: null }),
    );

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    expect(await screen.findByText(/retomada em 2, 7, 21 dias/i)).toBeInTheDocument();

    await usuario.click(screen.getByText("Cadência de retomada"));
    await usuario.click(screen.getByRole("button", { name: /deixar sem retomada/i }));

    expect(await screen.findByText(/sem retomada declarada/i)).toBeInTheDocument();
  });
});

describe("desafio de desbloqueio da missão (RF-09-26, RF-09-117, RF-09-118, RN-09-43)", () => {
  it("a bancada sinaliza a missão sem desafio", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Desafio de desbloqueio"));

    expect(
      await screen.findByText(/ainda não tem desafio de desbloqueio/i),
    ).toBeInTheDocument();
  });

  it("Mestre autor monta o desafio em forma de quiz da sua missão", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const declararEspiado = vi
      .spyOn(trilhasApi, "declararDesafioDeDesbloqueio")
      .mockResolvedValue(
        missao({
          tipo_do_desafio_de_desbloqueio: "quiz",
          perguntas_do_desbloqueio: [
            {
              id: "pergunta-1",
              ordem: 1,
              enunciado: "Quanto é 1 + 1?",
              alternativas: ["1", "2", "3", "4"],
              alternativa_correta: 2,
            },
          ],
        }),
      );

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Desafio de desbloqueio"));

    await usuario.type(screen.getByLabelText(/^enunciado da pergunta 1$/i), "Quanto é 1 + 1?");
    await usuario.type(screen.getByLabelText(/^alternativa 1 da pergunta 1$/i), "1");
    await usuario.type(screen.getByLabelText(/^alternativa 2 da pergunta 1$/i), "2");
    await usuario.type(screen.getByLabelText(/^alternativa 3 da pergunta 1$/i), "3");
    await usuario.type(screen.getByLabelText(/^alternativa 4 da pergunta 1$/i), "4");
    await usuario.click(
      screen.getByRole("radio", { name: /alternativa 2 da pergunta 1 é a correta/i }),
    );
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    await waitFor(() => expect(declararEspiado).toHaveBeenCalled());
    expect(declararEspiado).toHaveBeenCalledWith(
      "missao-1",
      expect.objectContaining({
        tipo: "quiz",
        perguntas: [
          {
            enunciado: "Quanto é 1 + 1?",
            alternativas: ["1", "2", "3", "4"],
            alternativa_correta: 2,
            // Pergunta nova nasce sem imagem, e a referência nula é como a
            // rota entende isso (`RF-09-119`).
            imagem_referencia: null,
          },
        ],
      }),
      "token-do-mestre",
    );
    expect(
      screen.queryByText(/ainda não tem desafio de desbloqueio/i),
    ).not.toBeInTheDocument();
  });

  it("declarar de novo substitui o desafio anterior na tela", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        missoes: [
          missao({
            atividades: [ATIVIDADE_DO_PRATICO],
            tipo_do_desafio_de_desbloqueio: "quiz",
            perguntas_do_desbloqueio: [
              {
                id: "pergunta-1",
                ordem: 1,
                enunciado: "Pergunta antiga",
                alternativas: ["a", "b", "c", "d"],
                alternativa_correta: 1,
              },
            ],
          }),
        ],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "declararDesafioDeDesbloqueio").mockResolvedValue(
      missao({
        tipo_do_desafio_de_desbloqueio: "pratico",
        desafio_de_desbloqueio_enunciado: "Monte o robô e mostre ao Mestre.",
        desafio_pratico_atividade_id: "atividade-1",
        atividades: [ATIVIDADE_DO_PRATICO],
        perguntas_do_desbloqueio: [],
      }),
    );

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Desafio de desbloqueio"));

    await usuario.click(await screen.findByRole("radio", { name: /desafio prático/i }));
    await usuario.selectOptions(
      screen.getByLabelText(/atividade que é o desafio prático/i),
      "atividade-1",
    );
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    expect(
      await screen.findByDisplayValue("Monte o robô e mostre ao Mestre."),
    ).toBeInTheDocument();
    expect(screen.queryByLabelText(/^alternativa 1 da pergunta 1$/i)).not.toBeInTheDocument();
  });

  it("o Mestre acrescenta e remove perguntas do quiz (RF-09-118)", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const declararEspiado = vi
      .spyOn(trilhasApi, "declararDesafioDeDesbloqueio")
      .mockResolvedValue(missao({ tipo_do_desafio_de_desbloqueio: "quiz" }));

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Desafio de desbloqueio"));

    await usuario.click(screen.getByRole("button", { name: /acrescentar pergunta/i }));
    await usuario.click(screen.getByRole("button", { name: /acrescentar pergunta/i }));
    expect(screen.getByLabelText(/^enunciado da pergunta 3$/i)).toBeInTheDocument();

    await usuario.click(screen.getByRole("button", { name: /remover pergunta 2/i }));
    expect(screen.queryByLabelText(/^enunciado da pergunta 3$/i)).not.toBeInTheDocument();

    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));
    await waitFor(() => expect(declararEspiado).toHaveBeenCalled());
    expect(declararEspiado.mock.calls[0][1].perguntas).toHaveLength(2);
  });

  it("o quiz sem nenhuma pergunta não grava (RN-09-43)", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const declararEspiado = vi.spyOn(trilhasApi, "declararDesafioDeDesbloqueio");

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Desafio de desbloqueio"));

    await usuario.click(screen.getByRole("button", { name: /remover pergunta 1/i }));
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    expect(
      await screen.findByText(/o quiz precisa de ao menos uma pergunta/i),
    ).toBeInTheDocument();
    expect(declararEspiado).not.toHaveBeenCalled();
  });

  it("a tela diz que passa quem acerta ao menos 60% (RN-05-45)", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Desafio de desbloqueio"));

    expect(
      await screen.findByText(/passa quem acerta ao menos 60% das perguntas/i),
    ).toBeInTheDocument();
  });

  it("o resumo do bloco diz quantas perguntas o quiz tem (RF-09-118)", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        missoes: [
          missao({
            tipo_do_desafio_de_desbloqueio: "quiz",
            perguntas_do_desbloqueio: [
              {
                id: "p1",
                ordem: 1,
                enunciado: "Uma",
                alternativas: ["a", "b", "c", "d"],
                alternativa_correta: 1,
              },
              {
                id: "p2",
                ordem: 2,
                enunciado: "Outra",
                alternativas: ["a", "b", "c", "d"],
                alternativa_correta: 2,
              },
            ],
          }),
        ],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));

    expect(await screen.findByText(/quiz com 2 pergunta\(s\)/i)).toBeInTheDocument();
  });
});

describe("a imagem da pergunta do quiz (RF-09-119)", () => {
  function missaoComQuizGravado(imagem_referencia: string | null = null) {
    return missao({
      tipo_do_desafio_de_desbloqueio: "quiz",
      perguntas_do_desbloqueio: [
        {
          id: "pergunta-1",
          ordem: 1,
          enunciado: "O que o gráfico mostra?",
          alternativas: ["a", "b", "c", "d"],
          alternativa_correta: 1,
          imagem_referencia,
        },
      ],
    });
  }

  async function abrirDesafioComQuizGravado(imagem_referencia: string | null = null) {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missaoComQuizGravado(imagem_referencia)] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Desafio de desbloqueio"));
    return usuario;
  }

  it("a tela diz o teto e os formatos antes do envio", async () => {
    await abrirDesafioComQuizGravado();

    expect(await screen.findByText(/até 1.0 MB, em JPG, PNG e WebP/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/imagem da pergunta 1 \(opcional\)/i)).toBeInTheDocument();
  });

  it("anexar mostra o progresso e a pergunta passa a ter imagem", async () => {
    const abrir = vi
      .spyOn(trilhasApi, "abrirEnvioDaImagemDaPergunta")
      .mockResolvedValue("/v1/armazenamento/sessoes/abc");
    vi.spyOn(trilhasApi, "enviarArquivo").mockImplementation(
      async (_endereco, arquivo, aoProgredir) => {
        aoProgredir(arquivo.size, arquivo.size);
      },
    );
    const confirmar = vi
      .spyOn(trilhasApi, "confirmarEnvioDaImagemDaPergunta")
      .mockResolvedValue({
        id: "pergunta-1",
        ordem: 1,
        enunciado: "O que o gráfico mostra?",
        alternativas: ["a", "b", "c", "d"],
        alternativa_correta: 1,
        imagem_referencia: "perguntas-do-desbloqueio/pergunta-1/imagem",
      });

    const usuario = await abrirDesafioComQuizGravado();
    const arquivo = new File(["conteudo"], "grafico.png", { type: "image/png" });
    await usuario.upload(screen.getByLabelText(/imagem da pergunta 1/i), arquivo);

    await waitFor(() => expect(confirmar).toHaveBeenCalled());
    expect(abrir).toHaveBeenCalledWith(
      "pergunta-1",
      "image/png",
      arquivo.size,
      "token-do-mestre",
    );
    expect(await screen.findByText(/esta pergunta tem imagem/i)).toBeInTheDocument();
  });

  it("imagem grande demais explica o motivo sem perder o que foi escrito", async () => {
    const abrir = vi.spyOn(trilhasApi, "abrirEnvioDaImagemDaPergunta");
    const usuario = await abrirDesafioComQuizGravado();

    await usuario.clear(screen.getByLabelText(/^enunciado da pergunta 1$/i));
    await usuario.type(
      screen.getByLabelText(/^enunciado da pergunta 1$/i),
      "Enunciado que não pode sumir",
    );
    const grande = new File([new Uint8Array(4 * 1024 * 1024)], "grande.png", {
      type: "image/png",
    });
    await usuario.upload(screen.getByLabelText(/imagem da pergunta 1/i), grande);

    expect(await screen.findByText(/4.0 MB e o limite é 1.0 MB/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/^enunciado da pergunta 1$/i)).toHaveValue(
      "Enunciado que não pode sumir",
    );
    // Nem uma sessão foi aberta: a recusa acontece antes de qualquer byte.
    expect(abrir).not.toHaveBeenCalled();
  });

  it("corrigir o texto e gravar de novo devolve a referência da imagem", async () => {
    const declararEspiado = vi
      .spyOn(trilhasApi, "declararDesafioDeDesbloqueio")
      .mockResolvedValue(missaoComQuizGravado("perguntas-do-desbloqueio/pergunta-1/imagem"));

    const usuario = await abrirDesafioComQuizGravado(
      "perguntas-do-desbloqueio/pergunta-1/imagem",
    );
    await usuario.type(screen.getByLabelText(/^enunciado da pergunta 1$/i), " mesmo?");
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    await waitFor(() => expect(declararEspiado).toHaveBeenCalled());
    expect(declararEspiado.mock.calls[0][1].perguntas?.[0].imagem_referencia).toBe(
      "perguntas-do-desbloqueio/pergunta-1/imagem",
    );
    // A imagem segue na tela depois da gravação: nenhum reenvio.
    expect(await screen.findByText(/esta pergunta tem imagem/i)).toBeInTheDocument();
  });

  it("regravar manda só os campos do contrato — nunca o id da pergunta", async () => {
    const declararEspiado = vi
      .spyOn(trilhasApi, "declararDesafioDeDesbloqueio")
      .mockResolvedValue(missaoComQuizGravado("perguntas-do-desbloqueio/pergunta-1/imagem"));

    const usuario = await abrirDesafioComQuizGravado(
      "perguntas-do-desbloqueio/pergunta-1/imagem",
    );
    await usuario.type(screen.getByLabelText(/^enunciado da pergunta 1$/i), " mesmo?");
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    await waitFor(() => expect(declararEspiado).toHaveBeenCalled());
    // A rota recusa campo fora dos previstos: o `id`, que a tela usa para
    // endereçar a imagem, derrubava a regravação com 422 (`RF-09-118`).
    expect(Object.keys(declararEspiado.mock.calls[0][1].perguntas?.[0] ?? {}).sort()).toEqual([
      "alternativa_correta",
      "alternativas",
      "enunciado",
      "imagem_referencia",
    ]);
  });

  it("a recusa do núcleo chega ao Mestre com o motivo, não em mensagem genérica", async () => {
    vi.spyOn(trilhasApi, "declararDesafioDeDesbloqueio").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem: "Toda pergunta do quiz exige quatro alternativas.",
        campo: "perguntas",
      }),
    );

    const usuario = await abrirDesafioComQuizGravado();
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    expect(
      await screen.findByText(/toda pergunta do quiz exige quatro alternativas/i),
    ).toBeInTheDocument();
  });

  it("grava uma pergunta sem gravar as outras (RF-09-120)", async () => {
    const corrigir = vi.spyOn(trilhasApi, "corrigirPerguntaDoDesbloqueio").mockResolvedValue({
      id: "pergunta-1",
      ordem: 1,
      enunciado: "O que o gráfico mostra? mesmo?",
      alternativas: ["a", "b", "c", "d"],
      alternativa_correta: 1,
      imagem_referencia: null,
    });
    const declarar = vi.spyOn(trilhasApi, "declararDesafioDeDesbloqueio");

    const usuario = await abrirDesafioComQuizGravado();
    await usuario.type(screen.getByLabelText(/^enunciado da pergunta 1$/i), " mesmo?");
    await usuario.click(screen.getByRole("button", { name: /salvar pergunta 1/i }));

    await waitFor(() => expect(corrigir).toHaveBeenCalled());
    expect(corrigir.mock.calls[0][0]).toBe("pergunta-1");
    expect(corrigir.mock.calls[0][1]).toEqual({
      enunciado: "O que o gráfico mostra? mesmo?",
      alternativas: ["a", "b", "c", "d"],
      alternativa_correta: 1,
    });
    // Gravar a pergunta nunca passa pela declaração do desafio inteiro.
    expect(declarar).not.toHaveBeenCalled();
  });

  it("a recusa de uma pergunta não derruba o que está escrito nas outras", async () => {
    vi.spyOn(trilhasApi, "corrigirPerguntaDoDesbloqueio").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem: "Toda pergunta do quiz exige quatro alternativas.",
        campo: "pergunta",
      }),
    );

    const usuario = await abrirDesafioComQuizGravado();
    await usuario.click(await screen.findByRole("button", { name: /acrescentar pergunta/i }));
    await usuario.type(
      screen.getByLabelText(/^enunciado da pergunta 2$/i),
      "Escrita que não pode sumir",
    );
    await usuario.click(screen.getByRole("button", { name: /salvar pergunta 1/i }));

    expect(
      await screen.findByText(/toda pergunta do quiz exige quatro alternativas/i),
    ).toBeInTheDocument();
    expect(screen.getByLabelText(/^enunciado da pergunta 2$/i)).toHaveValue(
      "Escrita que não pode sumir",
    );
  });

  it("anexar imagem a pergunta nova grava a pergunta sozinha (RF-09-120)", async () => {
    const acrescentar = vi
      .spyOn(trilhasApi, "acrescentarPerguntaDoDesbloqueio")
      .mockResolvedValue({
        id: "pergunta-2",
        ordem: 2,
        enunciado: "Pergunta nova",
        alternativas: ["a", "b", "c", "d"],
        alternativa_correta: 1,
        imagem_referencia: null,
      });
    const abrir = vi
      .spyOn(trilhasApi, "abrirEnvioDaImagemDaPergunta")
      .mockResolvedValue("/v1/armazenamento/sessoes/abc");
    vi.spyOn(trilhasApi, "enviarArquivo").mockResolvedValue(undefined);
    const confirmar = vi
      .spyOn(trilhasApi, "confirmarEnvioDaImagemDaPergunta")
      .mockResolvedValue({
        id: "pergunta-2",
        ordem: 2,
        enunciado: "Pergunta nova",
        alternativas: ["a", "b", "c", "d"],
        alternativa_correta: 1,
        imagem_referencia: "perguntas-do-desbloqueio/pergunta-2/imagem",
      });

    const usuario = await abrirDesafioComQuizGravado();
    await usuario.click(await screen.findByRole("button", { name: /acrescentar pergunta/i }));
    const arquivo = new File(["conteudo"], "grafico.png", { type: "image/png" });
    await usuario.upload(screen.getByLabelText(/imagem da pergunta 2/i), arquivo);

    // Um gesto só: a pergunta é gravada e o envio emenda com o id que voltou.
    await waitFor(() => expect(confirmar).toHaveBeenCalled());
    expect(acrescentar).toHaveBeenCalled();
    expect(abrir.mock.calls[0][0]).toBe("pergunta-2");
    expect(confirmar.mock.calls[0][0]).toBe("pergunta-2");
  });

  it("anexar imagem a pergunta incompleta diz o que falta e não abre envio", async () => {
    vi.spyOn(trilhasApi, "acrescentarPerguntaDoDesbloqueio").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem: "Toda pergunta do quiz exige quatro alternativas.",
        campo: "pergunta",
      }),
    );
    const abrir = vi.spyOn(trilhasApi, "abrirEnvioDaImagemDaPergunta");

    const usuario = await abrirDesafioComQuizGravado();
    await usuario.click(await screen.findByRole("button", { name: /acrescentar pergunta/i }));
    const arquivo = new File(["conteudo"], "grafico.png", { type: "image/png" });
    await usuario.upload(screen.getByLabelText(/imagem da pergunta 2/i), arquivo);

    expect(
      await screen.findByText(/toda pergunta do quiz exige quatro alternativas/i),
    ).toBeInTheDocument();
    expect(abrir).not.toHaveBeenCalled();
  });

  it("remover pergunta gravada passa pelo núcleo, que recusa a última", async () => {
    const remover = vi.spyOn(trilhasApi, "removerPerguntaDoDesbloqueio").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem: "O quiz precisa de ao menos uma pergunta.",
        campo: "pergunta",
      }),
    );

    const usuario = await abrirDesafioComQuizGravado();
    await usuario.click(await screen.findByRole("button", { name: /remover pergunta 1/i }));

    await waitFor(() => expect(remover).toHaveBeenCalledWith("pergunta-1", "token-do-mestre"));
    expect(
      await screen.findByText(/o quiz precisa de ao menos uma pergunta/i),
    ).toBeInTheDocument();
    // A pergunta recusada segue na tela.
    expect(screen.getByLabelText(/^enunciado da pergunta 1$/i)).toBeInTheDocument();
  });

  it("remover a imagem grava a pergunta sem referência", async () => {
    const declararEspiado = vi
      .spyOn(trilhasApi, "declararDesafioDeDesbloqueio")
      .mockResolvedValue(missaoComQuizGravado(null));

    const usuario = await abrirDesafioComQuizGravado(
      "perguntas-do-desbloqueio/pergunta-1/imagem",
    );
    await usuario.click(
      await screen.findByRole("button", { name: /remover imagem da pergunta 1/i }),
    );
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    await waitFor(() => expect(declararEspiado).toHaveBeenCalled());
    expect(declararEspiado.mock.calls[0][1].perguntas?.[0].imagem_referencia).toBeNull();
    expect(screen.queryByText(/esta pergunta tem imagem/i)).not.toBeInTheDocument();
  });
});

describe("O Mestre declara o desafio de coleta da missão (RF-09-27, RF-09-28)", () => {
  it("declara o desafio completo e ele passa a aparecer na missão", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "listarTiposDeColeta").mockResolvedValue([tipoDeColeta()]);
    const criarEspiado = vi
      .spyOn(trilhasApi, "criarDesafioDeColeta")
      .mockResolvedValue(desafioDeColeta());

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Desafios de coleta"));
    await usuario.click(
      await screen.findByRole("button", { name: /novo desafio de coleta/i }),
    );

    const formulario = screen.getByRole("form", { name: /novo desafio de coleta/i });
    await usuario.selectOptions(
      within(formulario).getByLabelText(/tipo de coleta/i),
      "tipo-1",
    );
    await usuario.selectOptions(within(formulario).getByLabelText(/cadência/i), "semanal");
    fireEvent.change(within(formulario).getByLabelText(/início da vigência/i), {
      target: { value: "2026-01-01T00:00" },
    });
    fireEvent.change(within(formulario).getByLabelText(/fim da vigência/i), {
      target: { value: "2026-12-31T00:00" },
    });
    await usuario.selectOptions(
      within(formulario).getByLabelText(/granularidade exigida/i),
      "rua",
    );
    await usuario.click(within(formulario).getByRole("button", { name: /declarar desafio/i }));

    await waitFor(() => expect(criarEspiado).toHaveBeenCalled());
    expect(criarEspiado).toHaveBeenCalledWith(
      expect.objectContaining({
        missao_id: "missao-1",
        tipo_de_coleta_id: "tipo-1",
        cadencia: "semanal",
        granularidade_exigida: "rua",
        registros_que_pontuam_por_periodo: 1,
      }),
      "token-do-mestre",
    );
    expect(await screen.findByText(/temperatura/i)).toBeInTheDocument();
    expect(
      screen.queryByText(/ainda não tem desafio de coleta declarado/i),
    ).not.toBeInTheDocument();
    // O bloco que permanece guarda o instante do formulário que fechou ao
    // gravar (documento 15 §6.2, design — decisão 5).
    expect(await screen.findByText(/salvo às/i)).toBeInTheDocument();
  });

  it("o tipo vem do catálogo, e a aplicação não oferece criar um novo", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "listarTiposDeColeta").mockResolvedValue([
      tipoDeColeta({ id: "tipo-ativo", nome: "Temperatura", ativo: true }),
      tipoDeColeta({ id: "tipo-inativo", nome: "Descontinuado", ativo: false }),
    ]);

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Desafios de coleta"));
    await usuario.click(
      await screen.findByRole("button", { name: /novo desafio de coleta/i }),
    );

    const formulario = screen.getByRole("form", { name: /novo desafio de coleta/i });
    const seletorDeTipo = within(formulario).getByLabelText(/tipo de coleta/i);
    expect(within(seletorDeTipo).getByText("Temperatura")).toBeInTheDocument();
    expect(within(seletorDeTipo).queryByText("Descontinuado")).not.toBeInTheDocument();
    expect(
      within(formulario).queryByRole("button", { name: /criar tipo/i }),
    ).not.toBeInTheDocument();
    expect(
      within(formulario).queryByRole("link", { name: /criar tipo/i }),
    ).not.toBeInTheDocument();
  });

  it("o tipo escolhido mostra a unidade que se mede", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "listarTiposDeColeta").mockResolvedValue([
      tipoDeColeta({ id: "tipo-1", nome: "Temperatura", unidade: "°C" }),
    ]);

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Desafios de coleta"));
    await usuario.click(
      await screen.findByRole("button", { name: /novo desafio de coleta/i }),
    );

    const formulario = screen.getByRole("form", { name: /novo desafio de coleta/i });
    await usuario.selectOptions(
      within(formulario).getByLabelText(/tipo de coleta/i),
      "tipo-1",
    );

    expect(within(formulario).getByText(/unidade:\s*°C/i)).toBeInTheDocument();
  });

  it("a vigência invertida recusada pelo núcleo vira mensagem simples", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "listarTiposDeColeta").mockResolvedValue([tipoDeColeta()]);
    vi.spyOn(trilhasApi, "criarDesafioDeColeta").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem: "A vigência não pode terminar antes de começar.",
        campo: "vigencia_fim",
      }),
    );

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Desafios de coleta"));
    await usuario.click(
      await screen.findByRole("button", { name: /novo desafio de coleta/i }),
    );

    const formulario = screen.getByRole("form", { name: /novo desafio de coleta/i });
    await usuario.selectOptions(
      within(formulario).getByLabelText(/tipo de coleta/i),
      "tipo-1",
    );
    fireEvent.change(within(formulario).getByLabelText(/início da vigência/i), {
      target: { value: "2026-12-31T00:00" },
    });
    fireEvent.change(within(formulario).getByLabelText(/fim da vigência/i), {
      target: { value: "2026-01-01T00:00" },
    });
    await usuario.click(within(formulario).getByRole("button", { name: /declarar desafio/i }));

    const recusa = await screen.findByRole("alert");
    expect(recusa).toHaveTextContent(/não pode terminar antes de começar/i);
    expect(recusa.textContent).not.toMatch(/erro_de_validacao/i);
    // A escrita recusada não produz marca (documento 15 §6.2).
    expect(screen.queryByText(/salvo às/i)).not.toBeInTheDocument();
  });

  it("a trilha em rascunho mostra o desafio de coleta já declarado", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        situacao: "rascunho",
        missoes: [missao({ desafios_de_coleta: [desafioDeColeta()] })],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "listarTiposDeColeta").mockResolvedValue([tipoDeColeta()]);

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Desafios de coleta"));

    expect(await screen.findByText(/temperatura/i)).toBeInTheDocument();
  });

  it("missão sem desafio de coleta é apresentada como tal", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Desafios de coleta"));

    expect(
      await screen.findByText(/ainda não tem desafio de coleta declarado/i),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("button", { name: /novo desafio de coleta/i }),
    ).toBeInTheDocument();
  });

  it("o formulário do desafio não declara etiqueta ODS", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "listarTiposDeColeta").mockResolvedValue([tipoDeColeta()]);

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Desafios de coleta"));
    await usuario.click(
      await screen.findByRole("button", { name: /novo desafio de coleta/i }),
    );

    const formulario = screen.getByRole("form", { name: /novo desafio de coleta/i });
    expect(within(formulario).queryByLabelText(/ods/i)).not.toBeInTheDocument();
    expect(within(formulario).queryByLabelText(/objetivo/i)).not.toBeInTheDocument();
  });

  it("a declaração não é oferecida na pré-visualização de trilha alheia", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByRole("button", { name: /pré-visualizar missão/i }));

    const preVisualizacao = await screen.findByRole("region", {
      name: /pré-visualização de primeira missão/i,
    });
    expect(
      within(preVisualizacao).queryByRole("button", { name: /novo desafio de coleta/i }),
    ).not.toBeInTheDocument();
  });
});

describe("autoria sem jargão técnico (RF-09-12)", () => {
  it("nenhum campo da autoria pede código, marcação ou configuração técnica", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();

    await usuario.click(await screen.findByRole("button", { name: /nova trilha/i }));
    const rotulosDaTrilha = screen.getAllByText(
      /^(nome|objetivo|área do conhecimento|poder)$/i,
    );
    expect(rotulosDaTrilha.length).toBeGreaterThan(0);

    for (const proibido of [/código/i, /html/i, /json/i, /configuração técnica/i]) {
      expect(screen.queryByText(proibido)).not.toBeInTheDocument();
    }
  });

  it("a recusa do núcleo chega traduzida, sem expor o código do erro na tela", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "criarMissao").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem: "Etapa do ciclo fora dos valores previstos.",
        campo: "etapa_do_ciclo",
      }),
    );

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByRole("button", { name: /nova missão/i }));
    await usuario.type(screen.getByLabelText(/título/i), "Missão qualquer");
    await usuario.selectOptions(screen.getByLabelText(/obrigatoriedade/i), "sim");
    await usuario.click(screen.getByRole("button", { name: /acrescentar missão/i }));

    // O erro não tem campo mapeado num Campo visível desta tela
    // (`etapa_do_ciclo` não tem `erroDeCampo` dedicado), então cai no aviso
    // de recusa genérico — mas nunca mostra o código cru do núcleo.
    await waitFor(() => expect(trilhasApi.criarMissao).toHaveBeenCalled());
    expect(screen.queryByText(/erro_de_validacao/i)).not.toBeInTheDocument();
  });
});

describe("culminância da trilha (RF-09-29, RF-09-30)", () => {
  it("Mestre declara a culminância e a tela passa a apresentá-la", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const declararCulminanciaEspiado = vi
      .spyOn(trilhasApi, "declararCulminancia")
      .mockResolvedValue(culminancia());

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Culminância"));
    await usuario.click(await screen.findByRole("button", { name: /declarar culminância/i }));
    await usuario.type(
      screen.getByLabelText(/descrição da criação esperada/i),
      "Um robô que resolve um problema da comunidade.",
    );
    await usuario.selectOptions(screen.getByLabelText(/modalidade/i), "individual");
    await usuario.type(
      screen.getByLabelText(/critério de validação/i),
      "O robô precisa funcionar.",
    );
    await usuario.click(screen.getByRole("button", { name: /^declarar culminância$/i }));

    await waitFor(() => expect(declararCulminanciaEspiado).toHaveBeenCalled());
    expect(
      await screen.findByText(/um robô que resolve um problema da comunidade/i),
    ).toBeInTheDocument();
  });

  it("critério de validação em falta é recusado no próprio campo", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const declararCulminanciaEspiado = vi.spyOn(trilhasApi, "declararCulminancia");

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Culminância"));
    await usuario.click(await screen.findByRole("button", { name: /declarar culminância/i }));
    await usuario.type(
      screen.getByLabelText(/descrição da criação esperada/i),
      "Descrição qualquer.",
    );
    await usuario.selectOptions(screen.getByLabelText(/modalidade/i), "individual");
    await usuario.click(screen.getByRole("button", { name: /^declarar culminância$/i }));

    expect(await screen.findByRole("alert")).toHaveTextContent(/critério de validação/i);
    expect(declararCulminanciaEspiado).not.toHaveBeenCalled();
  });

  it("a segunda declaração substitui a anterior na tela", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ culminancia: culminancia() }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "declararCulminancia").mockResolvedValue(
      culminancia({ descricao: "Uma horta comunitária." }),
    );

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    expect(
      await screen.findByText(/um robô que resolve um problema da comunidade/i),
    ).toBeInTheDocument();

    await usuario.click(await screen.findByText("Culminância"));
    await usuario.click(screen.getByRole("button", { name: /alterar culminância/i }));
    await usuario.click(screen.getByRole("button", { name: /salvar culminância/i }));

    expect(await screen.findByText(/uma horta comunitária/i)).toBeInTheDocument();
  });
});

describe("publicação da trilha (RF-09-05, RF-09-08, RF-09-82)", () => {
  it("trilha completa é publicada pelo autor", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const publicarTrilhaEspiado = vi.spyOn(trilhasApi, "publicarTrilha").mockResolvedValue({
      id: "trilha-1",
      nome: "Robô Educa",
      objetivo: "Construir o próprio robô.",
      area_do_conhecimento: "Programação e Robótica",
      poder_id: "poder-guerreiro",
      situacao: "publicada",
      motivo_da_situacao: null,
      etiquetas_ods: [],
      cobertura_ods: { objetivos: [], ciclo: "Ciclo 01" },
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByRole("button", { name: /publicar trilha/i }));

    await waitFor(() => expect(publicarTrilhaEspiado).toHaveBeenCalled());
    await waitFor(() =>
      expect(
        screen.queryByRole("button", { name: /publicar trilha/i }),
      ).not.toBeInTheDocument(),
    );
  });

  it("a recusa diz em linguagem simples que falta a culminância", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "publicarTrilha").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem: "Para publicar, ainda falta declarar: a culminância.",
      }),
    );

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByRole("button", { name: /publicar trilha/i }));

    const recusa = await screen.findByRole("alert");
    expect(recusa).toHaveTextContent(/falta declarar: a culminância/i);
    expect(recusa.textContent).not.toMatch(/erro_de_validacao/i);
  });

  it("a recusa lista as três travas que faltam, não apenas uma", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "publicarTrilha").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem:
          "Para publicar, ainda falta declarar: a missão de sondagem, o desafio de " +
          "coleta de dados reais e a culminância.",
      }),
    );

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByRole("button", { name: /publicar trilha/i }));

    const recusa = await screen.findByRole("alert");
    expect(recusa).toHaveTextContent(/missão de sondagem/i);
    expect(recusa).toHaveTextContent(/desafio de coleta/i);
    expect(recusa).toHaveTextContent(/culminância/i);
  });

  it("o Mestre republica a trilha corrigida e o motivo deixa de aparecer", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ situacao: "despublicada", motivo_da_situacao: "Conteúdo desatualizado." }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "publicarTrilha").mockResolvedValue({
      id: "trilha-1",
      nome: "Robô Educa",
      objetivo: "Construir o próprio robô.",
      area_do_conhecimento: "Programação e Robótica",
      poder_id: "poder-guerreiro",
      situacao: "publicada",
      motivo_da_situacao: null,
      etiquetas_ods: [],
      cobertura_ods: { objetivos: [], ciclo: "Ciclo 01" },
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    expect(await screen.findByText(/conteúdo desatualizado/i)).toBeInTheDocument();

    await usuario.click(screen.getByRole("button", { name: /publicar trilha/i }));

    await waitFor(() =>
      expect(screen.queryByText(/conteúdo desatualizado/i)).not.toBeInTheDocument(),
    );
  });

  it("a ação de publicar nunca aparece para trilha de outro Mestre, porque a lista já filtra por autoria", async () => {
    // `GET /trilhas/minhas` só devolve as trilhas do próprio Mestre em
    // sessão — a trilha de outro Mestre nunca chega a esta tela, logo a
    // ação de publicar nunca é oferecida para ela (`RF-09-05`, mesmo
    // fundamento da lista de trilhas).
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);

    expect(await screen.findByText(/nenhuma trilha criada/i)).toBeInTheDocument();
    expect(screen.queryByRole("button", { name: /publicar trilha/i })).not.toBeInTheDocument();
  });

  it("o painel aponta as três travas pendentes antes de qualquer tentativa de publicar", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));

    const painel = await screen.findByLabelText(/pendências para publicar/i);
    expect(painel).toHaveTextContent(/missão de sondagem/i);
    expect(painel).toHaveTextContent(/desafio de coleta/i);
    expect(painel).toHaveTextContent(/culminância/i);
  });

  it("o painel declara que não falta nada quando as três travas são atendidas", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        missoes: [missao({ e_sondagem: true, desafios_de_coleta: [desafioDeColeta()] })],
        culminancia: culminancia(),
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));

    const painel = await screen.findByLabelText(/pendências para publicar/i);
    expect(painel).toHaveTextContent(/não falta nada/i);
  });

  it("a trava declarada sai do painel sem que a tela seja recarregada", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "declararCulminancia").mockResolvedValue(culminancia());

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));

    expect(await screen.findByLabelText(/pendências para publicar/i)).toHaveTextContent(
      /culminância/i,
    );

    await usuario.click(await screen.findByText("Culminância"));
    await usuario.click(await screen.findByRole("button", { name: /declarar culminância/i }));
    await usuario.type(
      screen.getByLabelText(/descrição da criação esperada/i),
      "Um robô que resolve um problema da comunidade.",
    );
    await usuario.selectOptions(screen.getByLabelText(/modalidade/i), "individual");
    await usuario.type(
      screen.getByLabelText(/critério de validação/i),
      "O robô precisa funcionar.",
    );
    await usuario.click(screen.getByRole("button", { name: /^declarar culminância$/i }));

    await waitFor(() =>
      expect(screen.getByLabelText(/pendências para publicar/i)).not.toHaveTextContent(
        /culminância/i,
      ),
    );
  });

  it("o painel não impede a tentativa de publicar mesmo com trava pendente", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const publicarTrilhaEspiado = vi.spyOn(trilhasApi, "publicarTrilha").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem:
          "Para publicar, ainda falta declarar: a missão de sondagem, o desafio de " +
          "coleta de dados reais e a culminância.",
      }),
    );

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));

    expect(await screen.findByLabelText(/pendências para publicar/i)).toHaveTextContent(
      /culminância/i,
    );
    expect(screen.getByRole("button", { name: /publicar trilha/i })).toBeEnabled();

    await usuario.click(screen.getByRole("button", { name: /publicar trilha/i }));

    await waitFor(() => expect(publicarTrilhaEspiado).toHaveBeenCalled());
    const recusa = await screen.findByRole("alert");
    expect(recusa).toHaveTextContent(/falta declarar/i);
  });
});

describe("situação e motivo da despublicação na lista (RF-09-04, RF-09-10)", () => {
  it("a trilha despublicada mostra a situação e o motivo registrado pelo Admin", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ situacao: "despublicada", motivo_da_situacao: "Conteúdo desatualizado." }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);

    expect(await screen.findByText(/despublicada/i)).toBeInTheDocument();
    expect(screen.getByText(/conteúdo desatualizado/i)).toBeInTheDocument();
  });
});

describe("etiqueta ODS da trilha (RF-09-92, RF-09-12)", () => {
  function etiqueta(sobrescreve: Partial<EtiquetaOds> = {}): EtiquetaOds {
    return {
      id: "etiqueta-1",
      objetivo: 4,
      meta: null,
      trilha_id: "trilha-1",
      missao_id: null,
      ...sobrescreve,
    };
  }

  async function abrirATrilha(usuario: ReturnType<typeof userEvent.setup>) {
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("ODS da trilha"));
  }

  function comCatalogoVazio() {
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
  }

  it("Mestre etiqueta a trilha com objetivo e meta", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    comCatalogoVazio();
    const substituirEspiado = vi
      .spyOn(trilhasApi, "substituirEtiquetasOdsDaTrilha")
      .mockResolvedValue([etiqueta({ meta: "4.7" })]);

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await abrirATrilha(usuario);

    await usuario.click(screen.getByRole("button", { name: /etiquetar ods da trilha/i }));
    await usuario.click(screen.getByRole("button", { name: /acrescentar objetivo/i }));
    await usuario.selectOptions(screen.getByLabelText(/^objetivo 1$/i), "4");
    await usuario.type(screen.getByLabelText(/meta do objetivo 1/i), "4.7");
    await usuario.click(screen.getByRole("button", { name: /confirmar ods da trilha/i }));

    await waitFor(() =>
      expect(substituirEspiado).toHaveBeenCalledWith(
        "trilha-1",
        [{ objetivo: 4, meta: "4.7" }],
        "token-do-mestre",
      ),
    );
    expect(await screen.findByText(/ods 4 — meta 4\.7/i)).toBeInTheDocument();
  });

  it("Mestre etiqueta sem saber a meta", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    comCatalogoVazio();
    const substituirEspiado = vi
      .spyOn(trilhasApi, "substituirEtiquetasOdsDaTrilha")
      .mockResolvedValue([etiqueta({ objetivo: 13 })]);

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await abrirATrilha(usuario);

    await usuario.click(screen.getByRole("button", { name: /etiquetar ods da trilha/i }));
    await usuario.click(screen.getByRole("button", { name: /acrescentar objetivo/i }));
    await usuario.selectOptions(screen.getByLabelText(/^objetivo 1$/i), "13");
    await usuario.click(screen.getByRole("button", { name: /confirmar ods da trilha/i }));

    await waitFor(() =>
      expect(substituirEspiado).toHaveBeenCalledWith(
        "trilha-1",
        [{ objetivo: 13, meta: null }],
        "token-do-mestre",
      ),
    );
    expect(await screen.findByText(/^ods 13$/i)).toBeInTheDocument();
  });

  it("Mestre declara mais de um objetivo na trilha", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    comCatalogoVazio();
    vi.spyOn(trilhasApi, "substituirEtiquetasOdsDaTrilha").mockResolvedValue([
      etiqueta({ id: "etiqueta-4", objetivo: 4 }),
      etiqueta({ id: "etiqueta-13", objetivo: 13 }),
    ]);

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await abrirATrilha(usuario);

    await usuario.click(screen.getByRole("button", { name: /etiquetar ods da trilha/i }));
    await usuario.click(screen.getByRole("button", { name: /acrescentar objetivo/i }));
    await usuario.selectOptions(screen.getByLabelText(/^objetivo 1$/i), "4");
    await usuario.click(screen.getByRole("button", { name: /acrescentar objetivo/i }));
    await usuario.selectOptions(screen.getByLabelText(/^objetivo 2$/i), "13");
    await usuario.click(screen.getByRole("button", { name: /confirmar ods da trilha/i }));

    const declarados = await screen.findByRole("list", {
      name: /objetivos declarados — ods da trilha/i,
    });
    expect(within(declarados).getByText(/^ods 4$/i)).toBeInTheDocument();
    expect(within(declarados).getByText(/^ods 13$/i)).toBeInTheDocument();
  });

  it("o que o Mestre remove some da trilha", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        etiquetas_ods: [
          etiqueta({ id: "etiqueta-4", objetivo: 4 }),
          etiqueta({ id: "etiqueta-13", objetivo: 13 }),
        ],
        cobertura_ods: { objetivos: [4, 13], ciclo: "Ciclo 01" },
      }),
    ]);
    comCatalogoVazio();
    const substituirEspiado = vi
      .spyOn(trilhasApi, "substituirEtiquetasOdsDaTrilha")
      .mockResolvedValue([etiqueta({ id: "etiqueta-4", objetivo: 4 })]);

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await abrirATrilha(usuario);

    await usuario.click(screen.getByRole("button", { name: /alterar ods da trilha/i }));
    await usuario.click(screen.getByRole("button", { name: /remover objetivo 2/i }));
    await usuario.click(screen.getByRole("button", { name: /confirmar ods da trilha/i }));

    await waitFor(() =>
      expect(substituirEspiado).toHaveBeenCalledWith(
        "trilha-1",
        [{ objetivo: 4, meta: null }],
        "token-do-mestre",
      ),
    );
    const declarados = await screen.findByRole("list", {
      name: /objetivos declarados — ods da trilha/i,
    });
    expect(within(declarados).queryByText(/^ods 13$/i)).not.toBeInTheDocument();
  });

  it("o Mestre retira todas as etiquetas e a trilha segue publicável", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        etiquetas_ods: [etiqueta()],
        cobertura_ods: { objetivos: [4], ciclo: "Ciclo 01" },
      }),
    ]);
    comCatalogoVazio();
    vi.spyOn(trilhasApi, "substituirEtiquetasOdsDaTrilha").mockResolvedValue([]);

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await abrirATrilha(usuario);

    await usuario.click(screen.getByRole("button", { name: /alterar ods da trilha/i }));
    await usuario.click(screen.getByRole("button", { name: /remover objetivo 1/i }));
    await usuario.click(screen.getByRole("button", { name: /confirmar ods da trilha/i }));

    expect(await screen.findByText(/sem ods declarado/i)).toBeInTheDocument();
    // `RF-09-93`: a trilha sem etiqueta segue publicável no Ciclo 01.
    expect(screen.getByRole("button", { name: /publicar trilha/i })).toBeInTheDocument();
  });

  it("a etiquetagem nunca é oferecida em trilha alheia, porque a lista já filtra por autoria", async () => {
    // `GET /trilhas/minhas` só devolve as trilhas do próprio Mestre em
    // sessão — a trilha de outro Mestre nunca chega a esta tela, logo a
    // ação de etiquetar nunca é oferecida para ela (`RF-09-92`).
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([]);
    comCatalogoVazio();

    render(<TelaDeAutoria />);

    expect(await screen.findByText(/nenhuma trilha criada/i)).toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: /etiquetar ods da trilha/i }),
    ).not.toBeInTheDocument();
  });

  it("Mestre etiqueta a missão sem alterar o que a trilha apresenta", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        etiquetas_ods: [etiqueta()],
        cobertura_ods: { objetivos: [4], ciclo: "Ciclo 01" },
        missoes: [missao()],
      }),
    ]);
    comCatalogoVazio();
    const substituirNaMissao = vi
      .spyOn(trilhasApi, "substituirEtiquetasOdsDaMissao")
      .mockResolvedValue([
        etiqueta({
          id: "etiqueta-da-missao",
          objetivo: 13,
          trilha_id: null,
          missao_id: "missao-1",
        }),
      ]);
    const substituirNaTrilha = vi.spyOn(trilhasApi, "substituirEtiquetasOdsDaTrilha");

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await abrirATrilha(usuario);

    // A tela diz, na missão, que a etiqueta só é necessária quando ela toca
    // objetivo diferente do da trilha (`RF-09-98`).
    expect(screen.getByText(/responde pela etiqueta da trilha/i)).toBeInTheDocument();

    await usuario.click(await screen.findByText("ODS da missão"));
    await usuario.click(screen.getByRole("button", { name: /etiquetar ods da missão/i }));
    await usuario.click(screen.getByRole("button", { name: /acrescentar objetivo/i }));
    await usuario.selectOptions(screen.getByLabelText(/^objetivo 1$/i), "13");
    await usuario.click(screen.getByRole("button", { name: /confirmar ods da missão/i }));

    await waitFor(() => expect(substituirNaMissao).toHaveBeenCalled());
    expect(substituirNaTrilha).not.toHaveBeenCalled();
    const daTrilha = screen.getByRole("list", {
      name: /objetivos declarados — ods da trilha/i,
    });
    expect(within(daTrilha).getByText(/^ods 4$/i)).toBeInTheDocument();
    expect(within(daTrilha).queryByText(/^ods 13$/i)).not.toBeInTheDocument();
  });
});

describe("cobertura de ODS da trilha (RF-09-94, RN-01-24)", () => {
  function etiqueta(sobrescreve: Partial<EtiquetaOds> = {}): EtiquetaOds {
    return {
      id: "etiqueta-1",
      objetivo: 4,
      meta: null,
      trilha_id: "trilha-1",
      missao_id: null,
      ...sobrescreve,
    };
  }

  it("a cobertura reúne a trilha e as missões dela", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        etiquetas_ods: [etiqueta()],
        cobertura_ods: { objetivos: [4, 13], ciclo: "Ciclo 01" },
        missoes: [
          missao({
            etiquetas_ods: [
              etiqueta({
                id: "etiqueta-da-missao",
                objetivo: 13,
                trilha_id: null,
                missao_id: "missao-1",
              }),
            ],
          }),
        ],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Cobertura de ODS da trilha"));

    const cobertura = await screen.findByRole("region", {
      name: /cobertura de ods da trilha/i,
    });
    expect(within(cobertura).getByText(/ods 4, ods 13 · ciclo 01/i)).toBeInTheDocument();
  });

  it("a cobertura acompanha o que o Mestre acabou de declarar", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        etiquetas_ods: [etiqueta()],
        cobertura_ods: { objetivos: [4], ciclo: "Ciclo 01" },
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "substituirEtiquetasOdsDaTrilha").mockResolvedValue([
      etiqueta(),
      etiqueta({ id: "etiqueta-13", objetivo: 13 }),
    ]);

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("ODS da trilha"));

    await usuario.click(screen.getByRole("button", { name: /alterar ods da trilha/i }));
    await usuario.click(screen.getByRole("button", { name: /acrescentar objetivo/i }));
    await usuario.selectOptions(screen.getByLabelText(/^objetivo 2$/i), "13");
    await usuario.click(screen.getByRole("button", { name: /confirmar ods da trilha/i }));

    await usuario.click(await screen.findByText("Cobertura de ODS da trilha"));
    const cobertura = await screen.findByRole("region", {
      name: /cobertura de ods da trilha/i,
    });
    await waitFor(() =>
      expect(within(cobertura).getByText(/ods 4, ods 13 · ciclo 01/i)).toBeInTheDocument(),
    );
  });

  it("trilha sem etiqueta apresenta cobertura vazia, sem erro", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilha()]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));

    expect(
      await screen.findByText(/nenhum ods coberto por esta trilha ainda/i),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).not.toBeInTheDocument();
  });
});

async function abrirMissao() {
  const usuario = userEvent.setup();
  await usuario.click(await screen.findByText("Robô Educa"));
  await usuario.click(screen.getByRole("button", { name: /abrir/i }));
  return usuario;
}

describe("conteúdo da missão (RF-09-14, RF-09-15, RF-09-24)", () => {
  it("mostra o aviso de coleta do conteúdo autoral", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Conteúdo"));
    await usuario.click(await screen.findByRole("button", { name: /novo conteúdo/i }));

    expect(
      screen.getByText(/coleta o conteúdo autoral que você publica na missão/i),
    ).toHaveAttribute("role", "status");
  });

  it("Mestre escreve o texto da missão", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const criarConteudoEspiado = vi
      .spyOn(trilhasApi, "criarConteudo")
      .mockResolvedValue(conteudo({ corpo: "Texto escrito pelo Mestre." }));

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Conteúdo"));
    await usuario.click(await screen.findByRole("button", { name: /novo conteúdo/i }));
    await usuario.type(
      screen.getByLabelText(/texto da missão/i),
      "Texto escrito pelo Mestre.",
    );
    await usuario.click(screen.getByRole("button", { name: /salvar conteúdo/i }));

    await waitFor(() => expect(criarConteudoEspiado).toHaveBeenCalled());
    expect(criarConteudoEspiado.mock.calls[0][1]).toMatchObject({
      tipo: "texto",
      corpo: "Texto escrito pelo Mestre.",
      autoria: "propria",
    });
  });

  it("conteúdo de terceiro pede a fonte e não confirma sem ela", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const criarConteudoEspiado = vi.spyOn(trilhasApi, "criarConteudo");

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Conteúdo"));
    await usuario.click(await screen.findByRole("button", { name: /novo conteúdo/i }));
    await usuario.type(screen.getByLabelText(/texto da missão/i), "Trecho citado.");
    await usuario.selectOptions(screen.getByLabelText(/^autoria$/i), "terceiro");
    expect(await screen.findByLabelText(/^fonte$/i)).toBeInTheDocument();

    await usuario.click(screen.getByRole("button", { name: /salvar conteúdo/i }));

    expect(await screen.findByRole("alert")).toHaveTextContent(/fonte/i);
    expect(criarConteudoEspiado).not.toHaveBeenCalled();
  });

  it("reabre o conteúdo já gravado em sessão anterior, sem depender de onSalvo", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        missoes: [
          missao({
            conteudos: [
              conteudo({
                id: "conteudo-terceiro",
                tipo: "texto",
                corpo: "Trecho citado de outro autor.",
                autoria: "terceiro",
                fonte: "Autor Exemplo, 2020.",
              }),
            ],
            bibliografia: [bibliografia({ titulo: "Robótica Educativa — Sensores" })],
          }),
        ],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const criarConteudoEspiado = vi.spyOn(trilhasApi, "criarConteudo");
    const criarBibliografiaEspiada = vi.spyOn(trilhasApi, "criarBibliografia");

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Conteúdo"));

    expect(await screen.findByText(/fonte: autor exemplo, 2020\./i)).toBeInTheDocument();

    await usuario.click(await screen.findByText("Bibliografia"));
    expect(await screen.findByText(/robótica educativa — sensores/i)).toBeInTheDocument();

    expect(criarConteudoEspiado).not.toHaveBeenCalled();
    expect(criarBibliografiaEspiada).not.toHaveBeenCalled();
  });

  it("nenhum campo pede código, HTML ou marcação", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Conteúdo"));
    await usuario.click(await screen.findByRole("button", { name: /novo conteúdo/i }));

    expect(screen.queryByLabelText(/html|código|marcação/i)).not.toBeInTheDocument();
  });

  it("apresenta o conteúdo já gravado ao reabrir a missão, sem depender de gravação nesta sessão", async () => {
    // Conserto de `2026-09-15-leitura-de-conteudo-e-bibliografia-pelo-mestre`:
    // a leitura de `GET /trilhas/minhas` passa a trazer o conteúdo já
    // gravado — a tela nunca precisou mudar, porque já lia `missao.conteudos`
    // direto; o que faltava era a leitura devolver o dado.
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        missoes: [
          missao({
            conteudos: [
              conteudo({ id: "conteudo-texto", tipo: "texto", corpo: "Texto gravado antes." }),
              conteudo({ id: "conteudo-imagem", tipo: "imagem", corpo: null, ordem: 2 }),
            ],
          }),
        ],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const criarConteudoEspiado = vi.spyOn(trilhasApi, "criarConteudo");

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Conteúdo"));

    const secaoDeConteudo = await screen.findByLabelText(/conteúdo de primeira missão/i);
    // Desde a fatia 24 a linha traz o **rótulo derivado**, não o valor cru do
    // tipo: imprimir "texto" não distinguia dois conteúdos de texto na mesma
    // missão, e sem distinguir não há como escolher qual corrigir
    // (`RF-09-125`).
    expect(within(secaoDeConteudo).getByText("Texto gravado antes.")).toBeInTheDocument();
    expect(within(secaoDeConteudo).getByText("Imagem — envio pendente")).toBeInTheDocument();
    expect(criarConteudoEspiado).not.toHaveBeenCalled();
  });
});

describe("envio de vídeo e arquivo (RF-09-16 a RF-09-19, RF-09-115)", () => {
  async function escolherArquivoDeVideo(usuario: ReturnType<typeof userEvent.setup>) {
    await usuario.click(await screen.findByRole("button", { name: /novo conteúdo/i }));
    await usuario.selectOptions(screen.getByLabelText(/tipo de conteúdo/i), "video");
    const arquivo = new File([new Uint8Array(100)], "aula.mp4", { type: "video/mp4" });
    await usuario.upload(screen.getByLabelText(/^arquivo$/i), arquivo);
  }

  it("o envio mostra o progresso", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "criarConteudo").mockResolvedValue(
      conteudo({ tipo: "video", corpo: null }),
    );
    vi.spyOn(trilhasApi, "abrirEnvio").mockResolvedValue("/v1/armazenamento/sessoes/x");
    let liberarEnvio: (() => void) | undefined;
    vi.spyOn(trilhasApi, "enviarArquivo").mockImplementation(
      (_endereco, _arquivo, aoProgredir) =>
        new Promise<void>((resolve) => {
          aoProgredir(50, 100);
          liberarEnvio = resolve;
        }),
    );
    vi.spyOn(trilhasApi, "confirmarEnvio").mockResolvedValue(
      conteudo({ tipo: "video", referencia: "conteudos/1/arquivo", tamanho: 100 }),
    );

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Conteúdo"));
    await escolherArquivoDeVideo(usuario);
    await usuario.click(screen.getByRole("button", { name: /salvar conteúdo/i }));

    expect(await screen.findByText(/enviado 50%/i)).toBeInTheDocument();

    liberarEnvio?.();
    await waitFor(() => expect(trilhasApi.confirmarEnvio).toHaveBeenCalled());
  });

  it("a queda de rede retoma do ponto já enviado", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "criarConteudo").mockResolvedValue(
      conteudo({ id: "conteudo-video", tipo: "video", corpo: null }),
    );
    vi.spyOn(trilhasApi, "abrirEnvio").mockResolvedValue("/v1/armazenamento/sessoes/x");
    const enviarArquivoEspiado = vi.spyOn(trilhasApi, "enviarArquivo");
    enviarArquivoEspiado.mockRejectedValueOnce(new Error("A rede caiu."));
    enviarArquivoEspiado.mockResolvedValueOnce(undefined);
    const consultarProgressoEspiado = vi
      .spyOn(trilhasApi, "consultarProgressoDaSessao")
      .mockResolvedValue(40);
    vi.spyOn(trilhasApi, "confirmarEnvio").mockResolvedValue(
      conteudo({
        id: "conteudo-video",
        tipo: "video",
        referencia: "conteudos/x/arquivo",
        tamanho: 100,
      }),
    );

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Conteúdo"));
    await escolherArquivoDeVideo(usuario);
    await usuario.click(screen.getByRole("button", { name: /salvar conteúdo/i }));

    expect(await screen.findByText(/conexão caiu/i)).toBeInTheDocument();

    await usuario.click(screen.getByRole("button", { name: /tentar novamente/i }));

    await waitFor(() => expect(trilhasApi.confirmarEnvio).toHaveBeenCalled());
    expect(consultarProgressoEspiado).toHaveBeenCalledWith("/v1/armazenamento/sessoes/x", 100);
  });

  it("formato fora da lista é recusado em linguagem simples", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "criarConteudo").mockResolvedValue(
      conteudo({ tipo: "arquivo", corpo: null }),
    );
    vi.spyOn(trilhasApi, "abrirEnvio").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem:
          "Formato 'application/x-executable' não aceito. A lista aceita é MP4, WebM, JPG, PNG, WebP, MP3 e PDF.",
        campo: "tipo_mime",
      }),
    );

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Conteúdo"));
    await usuario.click(await screen.findByRole("button", { name: /novo conteúdo/i }));
    await usuario.selectOptions(screen.getByLabelText(/tipo de conteúdo/i), "arquivo");
    // O `accept` do campo já orienta a escolha (`RF-09-115`); a recusa
    // testada aqui é a do núcleo, que vale mesmo quando o navegador deixa
    // passar um arquivo fora do que o núcleo aceita de fato.
    const arquivo = new File([new Uint8Array(10)], "documento.pdf", {
      type: "application/pdf",
    });
    await usuario.upload(screen.getByLabelText(/^arquivo$/i), arquivo);
    await usuario.click(screen.getByRole("button", { name: /salvar conteúdo/i }));

    const recusa = await screen.findByRole("alert");
    expect(recusa).toHaveTextContent(/MP4, WebM, JPG, PNG, WebP, MP3 e PDF/i);
    expect(recusa.textContent).not.toMatch(/422|erro_de_validacao/i);
  });

  it("arquivo grande demais é recusado dizendo o tamanho e o limite", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "criarConteudo").mockResolvedValue(
      conteudo({ tipo: "video", corpo: null }),
    );
    vi.spyOn(trilhasApi, "abrirEnvio").mockRejectedValue(
      new ErroDaApi(413, {
        codigo: "arquivo_acima_do_teto",
        mensagem: "O arquivo tem 240 MB e o limite para este tipo de conteúdo é 200 MB.",
      }),
    );

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Conteúdo"));
    await escolherArquivoDeVideo(usuario);
    await usuario.click(screen.getByRole("button", { name: /salvar conteúdo/i }));

    const recusa = await screen.findByRole("alert");
    expect(recusa).toHaveTextContent(/240 MB/);
    expect(recusa).toHaveTextContent(/200 MB/);
    expect(recusa.textContent).not.toMatch(/413|arquivo_acima_do_teto/i);
  });
});

describe("bibliografia da missão (RF-09-21 a RF-09-23)", () => {
  it("entrada sem exemplar não apresenta disponibilidade nem crédito", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        missoes: [
          missao({
            bibliografia: [bibliografia({ item_patrimonial_id: null, disponivel: null })],
          }),
        ],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    await abrirMissao();

    expect(await screen.findByText(/robótica educativa/i)).toBeInTheDocument();
    expect(screen.queryByText(/disponível/i)).not.toBeInTheDocument();
    expect(screen.queryByText(/doado por/i)).not.toBeInTheDocument();
  });

  it("entrada com exemplar apresenta disponibilidade e o Apoiador creditado", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        missoes: [
          missao({
            bibliografia: [
              bibliografia({
                item_patrimonial_id: "item-1",
                disponivel: true,
                apoiador_nome: "Instituto Exemplo",
              }),
            ],
          }),
        ],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    await abrirMissao();

    expect(
      await screen.findByText(/exemplar disponível no ponto de apoio/i),
    ).toBeInTheDocument();
    expect(screen.getByText(/doado por instituto exemplo/i)).toBeInTheDocument();
  });

  it("entrada com exemplar e disponibilidade indeterminada nunca aparece como não disponível", async () => {
    // Conserto de `2026-09-15-leitura-de-conteudo-e-bibliografia-pelo-mestre`:
    // `GET /trilhas/minhas` nunca informa `ponto_de_apoio_id`, então toda
    // entrada vinculada a exemplar chega com `disponivel: null` —
    // indeterminado, nunca "não disponível" (`RF-09-22`, design — decisão 3).
    // O crédito ao Apoiador não depende do ponto de apoio e segue aparecendo.
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        missoes: [
          missao({
            bibliografia: [
              bibliografia({
                item_patrimonial_id: "item-1",
                disponivel: null,
                apoiador_nome: "Instituto Exemplo",
              }),
            ],
          }),
        ],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    await abrirMissao();

    expect(await screen.findByText(/robótica educativa/i)).toBeInTheDocument();
    expect(
      screen.getByText(/depende do ponto de apoio de cada guerreiro/i),
    ).toBeInTheDocument();
    expect(screen.getByText(/doado por instituto exemplo/i)).toBeInTheDocument();
    expect(screen.queryByText(/não disponível/i)).not.toBeInTheDocument();
    expect(
      screen.queryByText(/^exemplar disponível no ponto de apoio$/i),
    ).not.toBeInTheDocument();
  });

  it("não há campo para digitar o Apoiador", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(trilhasApi, "listarAcervo").mockResolvedValue([]);

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Bibliografia"));
    await usuario.click(await screen.findByRole("button", { name: /nova bibliografia/i }));

    expect(screen.queryByLabelText(/apoiador/i)).not.toBeInTheDocument();
  });
});

describe("pré-visualização da missão (RF-09-25)", () => {
  it("apresenta conteúdo e bibliografia como o Guerreiro(a) os verá", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        missoes: [
          missao({
            conteudos: [conteudo({ corpo: "Texto que o Guerreiro(a) vai ler." })],
            bibliografia: [bibliografia()],
          }),
        ],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByRole("button", { name: /pré-visualizar missão/i }));

    const preVisualizacao = await screen.findByRole("region", {
      name: /pré-visualização de primeira missão/i,
    });
    expect(
      within(preVisualizacao).getByText("Texto que o Guerreiro(a) vai ler."),
    ).toBeInTheDocument();
    expect(within(preVisualizacao).getByText(/robótica educativa/i)).toBeInTheDocument();
  });

  it("a pré-visualização não grava nada", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({
        missoes: [missao({ conteudos: [conteudo()], bibliografia: [bibliografia()] })],
      }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    const criarConteudoEspiado = vi.spyOn(trilhasApi, "criarConteudo");
    const criarBibliografiaEspiado = vi.spyOn(trilhasApi, "criarBibliografia");

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByRole("button", { name: /pré-visualizar missão/i }));
    await usuario.click(screen.getByRole("button", { name: /fechar pré-visualização/i }));

    expect(criarConteudoEspiado).not.toHaveBeenCalled();
    expect(criarBibliografiaEspiado).not.toHaveBeenCalled();
  });
});

describe("ordem dos blocos da missão (RF-09-25)", () => {
  it("os blocos seguem conteúdo, bibliografia, cadência, atividades, desbloqueio, recompensa, coleta e ODS, com a pré-visualização por último", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    await abrirMissao();

    const ORDEM_ESPERADA = [
      "Conteúdo",
      "Bibliografia",
      "Cadência de retomada",
      "Atividades",
      "Desafio de desbloqueio",
      "Recompensa pelo desbloqueio",
      "Desafios de coleta",
      "ODS da missão",
    ];
    const titulos = ORDEM_ESPERADA.map((titulo) => screen.getByText(titulo));
    for (let i = 1; i < titulos.length; i++) {
      expect(
        titulos[i - 1].compareDocumentPosition(titulos[i]) & Node.DOCUMENT_POSITION_FOLLOWING,
      ).toBeTruthy();
    }

    const preVisualizar = screen.getByRole("button", { name: /pré-visualizar missão/i });
    expect(
      titulos[titulos.length - 1].compareDocumentPosition(preVisualizar) &
        Node.DOCUMENT_POSITION_FOLLOWING,
    ).toBeTruthy();
  });
});

// `RF-09-26`, `RF-09-118`, `RF-09-119`: a leitura das trilhas do Mestre traz
// o desafio declarado, e é por ela que a tela reabre preenchida em sessão
// nova. Antes o desafio só existia na resposta da própria declaração, e o
// formulário voltava vazio depois de sair e entrar.
describe("o desafio declarado reabre na Área do Mestre (RF-09-26, RF-09-118)", () => {
  function missaoComQuiz(sobrescreve: Partial<MissaoDaTrilha> = {}) {
    return missao({
      tipo_do_desafio_de_desbloqueio: "quiz",
      perguntas_do_desbloqueio: [
        {
          id: "pergunta-1",
          ordem: 1,
          enunciado: "Quanto é 1 + 1?",
          alternativas: ["1", "2", "3", "4"],
          alternativa_correta: 2,
        },
        {
          id: "pergunta-2",
          ordem: 2,
          enunciado: "Quanto é 2 + 2?",
          alternativas: ["2", "3", "4", "5"],
          alternativa_correta: 3,
        },
      ],
      ...sobrescreve,
    });
  }

  async function abrirBloco(missaoDaVez: MissaoDaTrilha, rotulo = "Desafio de desbloqueio") {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missaoDaVez] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText(rotulo));
    return usuario;
  }

  it("o quiz declarado reabre preenchido, com a alternativa correta marcada", async () => {
    await abrirBloco(missaoComQuiz());

    expect(await screen.findByDisplayValue("Quanto é 1 + 1?")).toBeInTheDocument();
    expect(screen.getByDisplayValue("Quanto é 2 + 2?")).toBeInTheDocument();
    expect(
      screen.getByRole("radio", { name: /alternativa 2 da pergunta 1 é a correta/i }),
    ).toBeChecked();
    expect(
      screen.getByRole("radio", { name: /alternativa 3 da pergunta 2 é a correta/i }),
    ).toBeChecked();
    expect(
      screen.queryByText(/ainda não tem desafio de desbloqueio/i),
    ).not.toBeInTheDocument();
  });

  it("o resumo da linha reflete o quiz que a leitura trouxe", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missaoComQuiz()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    await abrirMissao();

    expect(await screen.findByText(/quiz com 2 pergunta\(s\)/i)).toBeInTheDocument();
    expect(screen.queryByText(/ainda sem desafio de desbloqueio/i)).not.toBeInTheDocument();
  });

  it("o desafio prático reabre com a atividade marcada", async () => {
    await abrirBloco(
      missao({
        tipo_do_desafio_de_desbloqueio: "pratico",
        desafio_de_desbloqueio_enunciado: "Monte o robô e mostre ao Mestre.",
        desafio_pratico_atividade_id: "atividade-1",
        atividades: [ATIVIDADE_DO_PRATICO],
        perguntas_do_desbloqueio: [],
      }),
    );

    expect(
      await screen.findByDisplayValue("Monte o robô e mostre ao Mestre."),
    ).toBeInTheDocument();
    expect(screen.getByRole("radio", { name: /desafio prático/i })).toBeChecked();
  });

  it("missão sem desafio segue sinalizada como sem desafio", async () => {
    await abrirBloco(missao());

    expect(
      await screen.findByText(/ainda não tem desafio de desbloqueio/i),
    ).toBeInTheDocument();
  });

  it("o Mestre autor vê a imagem que anexou (RF-09-119)", async () => {
    vi.stubGlobal("URL", {
      ...URL,
      createObjectURL: vi.fn(() => "blob:imagem-da-pergunta-1"),
      revokeObjectURL: vi.fn(),
    });
    const ler = vi
      .spyOn(trilhasApi, "lerImagemDaPergunta")
      .mockResolvedValue(new Blob(["bytes"], { type: "image/png" }));

    await abrirBloco(
      missaoComQuiz({
        perguntas_do_desbloqueio: [
          {
            id: "pergunta-1",
            ordem: 1,
            enunciado: "O que o gráfico mostra?",
            alternativas: ["a", "b", "c", "d"],
            alternativa_correta: 1,
            imagem_referencia: "perguntas-do-desbloqueio/pergunta-1/imagem",
          },
        ],
      }),
    );

    const imagem = await screen.findByRole("img", {
      name: /imagem da pergunta 1: o que o gráfico mostra\?/i,
    });
    expect(imagem).toHaveAttribute("src", "blob:imagem-da-pergunta-1");
    expect(ler).toHaveBeenCalledWith("pergunta-1", "token-do-mestre");
    // A mesma moldura de tamanho fixo da pré-visualização (decisão do
    // fundador de 2026-09-17).
    expect(imagem.closest(".cg-midia-do-nucleo")).not.toBeNull();
    // E a imagem anexada amplia em tela cheia ao toque (decisão do fundador
    // de 2026-11-11).
    expect(
      screen.getByRole("button", {
        name: /ampliar imagem: imagem da pergunta 1: o que o gráfico mostra\?/i,
      }),
    ).toBeInTheDocument();
    vi.unstubAllGlobals();
  });

  it("imagem que não carrega avisa e não trava a edição (RF-09-119)", async () => {
    vi.spyOn(trilhasApi, "lerImagemDaPergunta").mockRejectedValue(new Error("caiu a rede"));
    const declarar = vi
      .spyOn(trilhasApi, "declararDesafioDeDesbloqueio")
      .mockResolvedValue(missaoComQuiz());

    const usuario = await abrirBloco(
      missaoComQuiz({
        perguntas_do_desbloqueio: [
          {
            id: "pergunta-1",
            ordem: 1,
            enunciado: "O que o gráfico mostra?",
            alternativas: ["a", "b", "c", "d"],
            alternativa_correta: 1,
            imagem_referencia: "perguntas-do-desbloqueio/pergunta-1/imagem",
          },
        ],
      }),
    );

    expect(await screen.findByText(/essa imagem não abriu agora/i)).toBeInTheDocument();
    await usuario.clear(screen.getByLabelText(/^enunciado da pergunta 1$/i));
    await usuario.type(screen.getByLabelText(/^enunciado da pergunta 1$/i), "Corrigido");
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    await waitFor(() => expect(declarar).toHaveBeenCalled());
  });

  it("a imagem da pergunta declarada em sessão anterior é anexada sem gravar antes", async () => {
    const abrir = vi
      .spyOn(trilhasApi, "abrirEnvioDaImagemDaPergunta")
      .mockResolvedValue("/v1/armazenamento/sessoes/abc");
    vi.spyOn(trilhasApi, "enviarArquivo").mockImplementation(
      async (_endereco, arquivo, aoProgredir) => {
        aoProgredir(arquivo.size, arquivo.size);
      },
    );
    const confirmar = vi
      .spyOn(trilhasApi, "confirmarEnvioDaImagemDaPergunta")
      .mockResolvedValue({
        id: "pergunta-1",
        ordem: 1,
        enunciado: "Quanto é 1 + 1?",
        alternativas: ["1", "2", "3", "4"],
        alternativa_correta: 2,
        imagem_referencia: "perguntas-do-desbloqueio/pergunta-1/imagem",
      });

    const usuario = await abrirBloco(missaoComQuiz());
    const arquivo = new File(["conteudo"], "grafico.png", { type: "image/png" });
    await usuario.upload(screen.getByLabelText(/imagem da pergunta 1 \(opcional\)/i), arquivo);

    await waitFor(() => expect(confirmar).toHaveBeenCalled());
    expect(abrir).toHaveBeenCalledWith(
      "pergunta-1",
      "image/png",
      arquivo.size,
      "token-do-mestre",
    );
    expect(
      screen.queryByText(/grave o desafio antes de anexar a imagem/i),
    ).not.toBeInTheDocument();
  });
});

// `RF-09-81`, `RN-09-30`, `RN-05-46`: a sondagem abre a trilha ao ser
// respondida — o corte de 60% não se aplica a ela, e ela é sempre quiz.
describe("a sondagem se chama pelo nome na Área do Mestre (RF-09-81, RN-09-30)", () => {
  const SONDAGEM = missao({ titulo: "De onde a turma parte", e_sondagem: true });

  // Duas coisas se chamam "Sondagem" na tela: a etiqueta da linha e o rótulo
  // do bloco recolhível. O teste mira o rótulo.
  function rotuloDoBloco() {
    return screen.findByText("Sondagem", { selector: ".cg-bloco-recolhivel__titulo" });
  }

  async function abrirSondagem(missaoDaVez = SONDAGEM) {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missaoDaVez] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await rotuloDoBloco());
    return usuario;
  }

  it("o bloco se chama Sondagem e diz que ela abre a trilha", async () => {
    await abrirSondagem();

    expect(
      await screen.findByText(
        /essa sondagem abre a trilha e mostra a você de onde a turma parte/i,
      ),
    ).toBeInTheDocument();
    expect(
      screen.queryByText(/esse desafio é que abre a missão seguinte/i),
    ).not.toBeInTheDocument();
  });

  it("a sondagem grava pergunta a pergunta como qualquer quiz (RF-09-120)", async () => {
    const corrigir = vi.spyOn(trilhasApi, "corrigirPerguntaDoDesbloqueio").mockResolvedValue({
      id: "pergunta-da-sondagem",
      ordem: 1,
      enunciado: "De onde você parte? mesmo?",
      alternativas: ["a", "b", "c", "d"],
      alternativa_correta: 1,
      imagem_referencia: null,
    });

    const usuario = await abrirSondagem(
      missao({
        titulo: "De onde a turma parte",
        e_sondagem: true,
        tipo_do_desafio_de_desbloqueio: "quiz",
        perguntas_do_desbloqueio: [
          {
            id: "pergunta-da-sondagem",
            ordem: 1,
            enunciado: "De onde você parte?",
            alternativas: ["a", "b", "c", "d"],
            alternativa_correta: 1,
          },
        ],
      }),
    );
    await usuario.type(screen.getByLabelText(/^enunciado da pergunta 1$/i), " mesmo?");
    await usuario.click(screen.getByRole("button", { name: /salvar pergunta 1/i }));

    await waitFor(() => expect(corrigir).toHaveBeenCalled());
    expect(corrigir.mock.calls[0][0]).toBe("pergunta-da-sondagem");
  });

  it("a sondagem não anuncia o corte de 60%", async () => {
    await abrirSondagem();

    expect(await screen.findByText(/aqui não tem passar nem reprovar/i)).toBeInTheDocument();
    expect(screen.queryByText(/passa quem acerta ao menos 60%/i)).not.toBeInTheDocument();
  });

  it("a sondagem não oferece a escolha de desafio prático", async () => {
    await abrirSondagem();

    await screen.findByLabelText(/^enunciado da pergunta 1$/i);
    expect(screen.queryByRole("radio", { name: /desafio prático/i })).not.toBeInTheDocument();
    expect(screen.queryByRole("radio", { name: /^quiz$/i })).not.toBeInTheDocument();
  });

  it("a sondagem sem perguntas é dita como sondagem", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [SONDAGEM] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();

    expect(await screen.findByText(/sondagem ainda sem perguntas\./i)).toBeInTheDocument();
    await usuario.click(await rotuloDoBloco());
    expect(
      await screen.findByText(/esta sondagem ainda não tem perguntas/i),
    ).toBeInTheDocument();
  });

  it("a missão comum segue com o corte de 60% e com a escolha de tipo", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Desafio de desbloqueio"));

    expect(await screen.findByText(/passa quem acerta ao menos 60%/i)).toBeInTheDocument();
    expect(screen.getByRole("radio", { name: /desafio prático/i })).toBeInTheDocument();
  });
});

// --- Conserto: a culminância reabre e a pré-visualização é fiel ----------

describe("a culminância gravada reabre entre sessões (RF-09-29, RF-09-30)", () => {
  async function abrirTrilha(trilhaDoMestre: TrilhaDoMestre) {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([trilhaDoMestre]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    return usuario;
  }

  it("a culminância declarada em sessão anterior aparece ao reabrir a trilha", async () => {
    const usuario = await abrirTrilha(trilha({ culminancia: culminancia() }));

    await usuario.click(await screen.findByText("Culminância"));

    expect(
      await screen.findByText(/um robô que resolve um problema da comunidade/i),
    ).toBeInTheDocument();
    expect(screen.getByText(/o robô precisa funcionar/i)).toBeInTheDocument();
    expect(
      screen.queryByText(/ainda não tem a culminância declarada/i),
    ).not.toBeInTheDocument();
  });

  it("o botão oferece alterar, e o formulário nasce preenchido", async () => {
    const usuario = await abrirTrilha(trilha({ culminancia: culminancia() }));

    await usuario.click(await screen.findByText("Culminância"));
    await usuario.click(await screen.findByRole("button", { name: /alterar culminância/i }));

    // Formulário vazio faria o Mestre redigitar por cima e perder o critério
    // já escrito, porque a segunda declaração substitui a primeira.
    expect(screen.getByLabelText(/descrição da criação esperada/i)).toHaveValue(
      "Um robô que resolve um problema da comunidade.",
    );
    expect(screen.getByLabelText(/critério de validação/i)).toHaveValue(
      "O robô precisa funcionar.",
    );
    expect(screen.getByLabelText(/modalidade/i)).toHaveValue("individual");
  });

  it("o painel de pendências não acusa a culminância que já existe (RF-09-06)", async () => {
    await abrirTrilha(trilha({ culminancia: culminancia() }));

    const painel = await screen.findByLabelText("Pendências para publicar");
    expect(within(painel).getByText(/ainda falta declarar/i).textContent).not.toMatch(
      /culminância/i,
    );
  });

  it("trilha sem culminância segue dizendo que falta declará-la", async () => {
    const usuario = await abrirTrilha(trilha({ culminancia: null }));

    await usuario.click(await screen.findByText("Culminância"));

    // O resumo do bloco e o corpo dele dizem o mesmo: dois casamentos, e é
    // esse o texto que o defeito exibia com a culminância já gravada.
    expect(
      await screen.findAllByText(/ainda não tem a culminância declarada/i),
    ).not.toHaveLength(0);
    expect(
      screen.getByRole("button", { name: /^declarar culminância$/i }),
    ).toBeInTheDocument();
  });
});

describe("a pré-visualização mostra o que o Guerreiro(a) verá (RF-09-25)", () => {
  async function preVisualizar(missaoDaTrilha: MissaoDaTrilha) {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missaoDaTrilha] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByRole("button", { name: /pré-visualizar missão/i }));
    return usuario;
  }

  it("apresenta as atividades declaradas, que é como o Guerreiro(a) entrega", async () => {
    await preVisualizar(missao({ atividades: [atividade()] }));

    const lista = await screen.findByLabelText("Atividades da missão");
    expect(within(lista).getByText(/montagem do robô/i)).toBeInTheDocument();
  });

  it("apresenta o aviso de missão opcional", async () => {
    await preVisualizar(missao({ obrigatoria: false }));

    expect(await screen.findByText(/essa missão é opcional/i)).toBeInTheDocument();
  });

  it("apresenta o desafio de desbloqueio em leitura", async () => {
    await preVisualizar(
      missao({
        tipo_do_desafio_de_desbloqueio: "pratico",
        desafio_de_desbloqueio_enunciado: "Monte o robô e grave um vídeo.",
      }),
    );

    expect(await screen.findByText(/monte o robô e grave um vídeo/i)).toBeInTheDocument();
  });

  it("credita o Mestre pelo nick em sessão (RF-09-114)", async () => {
    vi.mocked(perfilApi.lerIdentidade).mockResolvedValue({
      nick: "MestreZeferina",
      avatar: null,
    });

    await preVisualizar(missao());

    expect(await screen.findByText(/crédito: mestrezeferina/i)).toBeInTheDocument();
  });

  it("sem nick declarado, o crédito cai no texto de reserva", async () => {
    await preVisualizar(missao());

    expect(await screen.findByText(/crédito: mestre autor/i)).toBeInTheDocument();
  });

  it("exibe a imagem enviada, em vez de descrevê-la (RF-09-14)", async () => {
    vi.stubGlobal("URL", {
      ...URL,
      createObjectURL: vi.fn(() => "blob:conteudo-1"),
      revokeObjectURL: vi.fn(),
    });
    const ler = vi
      .spyOn(trilhasApi, "lerArquivoDoConteudo")
      .mockResolvedValue(new Blob(["bytes"], { type: "image/png" }));

    await preVisualizar(
      missao({
        conteudos: [
          conteudo({
            tipo: "imagem",
            corpo: null,
            referencia: "conteudos/conteudo-1/arquivo",
          }),
        ],
      }),
    );

    const imagem = (await screen.findByRole("img")) as HTMLImageElement;
    expect(imagem.src).toBe("blob:conteudo-1");
    expect(ler).toHaveBeenCalledWith("conteudo-1", "token-do-mestre");
    // A referência do armazenamento nunca chega à tela como se fosse o
    // conteúdo — era isso que a frase "Arquivo enviado." escondia.
    expect(screen.queryByText(/conteudos\/conteudo-1\/arquivo/)).not.toBeInTheDocument();
    // A moldura de tamanho fixo é a mesma para toda mídia do núcleo
    // (`RF-09-25`, `RF-09-119`, decisão do fundador de 2026-09-17).
    expect(imagem.closest(".cg-midia-do-nucleo")).not.toBeNull();

    // Tocar na imagem a abre em tela cheia, e o toque fora fecha (decisão do
    // fundador de 2026-11-11).
    const usuario = userEvent.setup();
    await usuario.click(screen.getByRole("button", { name: /ampliar imagem/i }));
    const dialogo = screen.getByRole("dialog");
    expect(dialogo).toHaveClass("cg-dialogo--tela-cheia");
    await usuario.click(dialogo);
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
  });

  it("exibe o vídeo enviado na mesma moldura de tamanho fixo da imagem", async () => {
    vi.stubGlobal("URL", {
      ...URL,
      createObjectURL: vi.fn(() => "blob:conteudo-1"),
      revokeObjectURL: vi.fn(),
    });
    vi.spyOn(trilhasApi, "lerArquivoDoConteudo").mockResolvedValue(
      new Blob(["bytes"], { type: "video/mp4" }),
    );

    await preVisualizar(
      missao({
        conteudos: [
          conteudo({
            tipo: "video",
            corpo: null,
            referencia: "conteudos/conteudo-1/arquivo",
          }),
        ],
      }),
    );

    const video = (await screen.findByLabelText(
      /vídeo de primeira missão/i,
    )) as HTMLVideoElement;
    expect(video.tagName).toBe("VIDEO");
    expect(video.closest(".cg-midia-do-nucleo")).not.toBeNull();
    // Só a imagem amplia (decisão do fundador de 2026-11-11).
    expect(screen.queryByRole("button", { name: /ampliar imagem/i })).not.toBeInTheDocument();
  });

  it("diz que o envio está pendente quando o arquivo não foi confirmado", async () => {
    const ler = vi.spyOn(trilhasApi, "lerArquivoDoConteudo");

    await preVisualizar(
      missao({ conteudos: [conteudo({ tipo: "video", corpo: null, referencia: null })] }),
    );

    expect(await screen.findByText(/envio ainda não concluído/i)).toBeInTheDocument();
    expect(ler).not.toHaveBeenCalled();
  });

  it("apresenta a imagem da pergunta do quiz, como o Guerreiro(a) a verá (RF-09-119)", async () => {
    vi.stubGlobal("URL", {
      ...URL,
      createObjectURL: vi.fn(() => "blob:imagem-da-pergunta-1"),
      revokeObjectURL: vi.fn(),
    });
    const ler = vi
      .spyOn(trilhasApi, "lerImagemDaPergunta")
      .mockResolvedValue(new Blob(["bytes"], { type: "image/png" }));

    await preVisualizar(
      missao({
        tipo_do_desafio_de_desbloqueio: "quiz",
        perguntas_do_desbloqueio: [
          {
            id: "pergunta-1",
            ordem: 1,
            enunciado: "O que o gráfico mostra?",
            alternativas: ["a", "b", "c", "d"],
            alternativa_correta: 1,
            imagem_referencia: "perguntas-do-desbloqueio/pergunta-1/imagem",
          },
        ],
      }),
    );

    const imagem = (await screen.findByRole("img")) as HTMLImageElement;
    expect(imagem.src).toBe("blob:imagem-da-pergunta-1");
    expect(ler).toHaveBeenCalledWith("pergunta-1", "token-do-mestre");
    expect(imagem.closest(".cg-midia-do-nucleo")).not.toBeNull();
    expect(screen.getByRole("button", { name: /ampliar imagem/i })).toBeInTheDocument();
    vi.unstubAllGlobals();
  });
});

// Fatia 24: `RF-09-123` a `RF-09-126`, `RN-09-45` e `RN-09-46`, das quatro
// decisões do fundador de 2026-10-27.
describe("corrigir, remover, exibir e ordenar o conteúdo (RF-09-123 a RF-09-126)", () => {
  function montarComConteudos(
    conteudos: ConteudoDaMissao[],
    situacao: TrilhaDoMestre["situacao"] = "rascunho",
  ) {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ situacao, missoes: [missao({ conteudos })] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
  }

  async function abrirBlocoDeConteudo() {
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByText("Conteúdo"));
    return usuario;
  }

  it("distingue três conteúdos de texto pelo rótulo derivado", async () => {
    montarComConteudos([
      conteudo({ id: "c1", corpo: "Primeiro trecho da missão." }),
      conteudo({ id: "c2", ordem: 2, corpo: "Segundo trecho da missão." }),
      conteudo({ id: "c3", ordem: 3, corpo: "Terceiro trecho da missão." }),
    ]);

    render(<TelaDeAutoria />);
    await abrirBlocoDeConteudo();

    const secao = await screen.findByLabelText(/conteúdo de primeira missão/i);
    expect(within(secao).getByText("Primeiro trecho da missão.")).toBeInTheDocument();
    expect(within(secao).getByText("Segundo trecho da missão.")).toBeInTheDocument();
    expect(within(secao).getByText("Terceiro trecho da missão.")).toBeInTheDocument();
    // Nenhuma linha diz o valor cru do tipo, que repetia entre conteúdos.
    expect(within(secao).queryByText("texto")).not.toBeInTheDocument();
  });

  it("identifica o link externo pelo domínio", async () => {
    montarComConteudos([
      conteudo({
        id: "c-link",
        tipo: "link_externo",
        corpo: null,
        endereco: "https://video.exemplo.org/aula/42",
      }),
    ]);

    render(<TelaDeAutoria />);
    await abrirBlocoDeConteudo();

    const secao = await screen.findByLabelText(/conteúdo de primeira missão/i);
    expect(within(secao).getByText("video.exemplo.org")).toBeInTheDocument();
  });

  it("traz a fonte do terceiro na linha do conteúdo", async () => {
    montarComConteudos([
      conteudo({ id: "c-terceiro", autoria: "terceiro", fonte: "Autor Exemplo, 2020." }),
    ]);

    render(<TelaDeAutoria />);
    await abrirBlocoDeConteudo();

    const secao = await screen.findByLabelText(/conteúdo de primeira missão/i);
    expect(within(secao).getByText(/fonte: Autor Exemplo, 2020\./)).toBeInTheDocument();
  });

  it("diz pendente o conteúdo cujo envio nunca foi confirmado", async () => {
    montarComConteudos([conteudo({ id: "c-video", tipo: "video", corpo: null })]);

    render(<TelaDeAutoria />);
    await abrirBlocoDeConteudo();

    const secao = await screen.findByLabelText(/conteúdo de primeira missão/i);
    expect(within(secao).getByText("Vídeo — envio pendente")).toBeInTheDocument();
  });

  it("não busca arquivo algum ao abrir a tela, e busca quando o Mestre pede", async () => {
    // `RN-09-46`: `BlocoRecolhivel` monta os filhos mesmo fechado e
    // `MidiaDoNucleo` busca os bytes na montagem — exibir de saída faria a
    // abertura da trilha puxar os arquivos de todas as missões da etapa.
    montarComConteudos([
      conteudo({
        id: "c-imagem",
        tipo: "imagem",
        corpo: null,
        referencia: "conteudos/c-imagem/arquivo",
        tamanho: 2 * 1024 * 1024,
      }),
    ]);
    const ler = vi
      .spyOn(trilhasApi, "lerArquivoDoConteudo")
      .mockResolvedValue(new Blob(["bytes"], { type: "image/png" }));

    render(<TelaDeAutoria />);
    const usuario = await abrirBlocoDeConteudo();

    const secao = await screen.findByLabelText(/conteúdo de primeira missão/i);
    expect(within(secao).getByText("Imagem — 2.0 MB")).toBeInTheDocument();
    expect(ler).not.toHaveBeenCalled();

    await usuario.click(within(secao).getByRole("button", { name: /exibir imagem/i }));

    await waitFor(() => expect(ler).toHaveBeenCalledWith("c-imagem", "token-do-mestre"));
  });

  it("corrige o texto já gravado pela rota de correção", async () => {
    montarComConteudos([conteudo({ id: "c1", corpo: "Corpo com erro de digitacao." })]);
    const corrigir = vi
      .spyOn(trilhasApi, "corrigirConteudo")
      .mockResolvedValue(conteudo({ id: "c1", corpo: "Corpo corrigido." }));

    render(<TelaDeAutoria />);
    const usuario = await abrirBlocoDeConteudo();
    await usuario.click(await screen.findByRole("button", { name: /^corrigir$/i }));

    const campo = await screen.findByLabelText(/texto da missão/i);
    await usuario.clear(campo);
    await usuario.type(campo, "Corpo corrigido.");
    await usuario.click(screen.getByRole("button", { name: /salvar correção/i }));

    await waitFor(() =>
      expect(corrigir).toHaveBeenCalledWith(
        "c1",
        expect.objectContaining({ corpo: "Corpo corrigido.", autoria: "propria" }),
        "token-do-mestre",
      ),
    );
  });

  it("não oferece a troca do tipo na correção, e diz o caminho", async () => {
    montarComConteudos([
      conteudo({
        id: "c-video",
        tipo: "video",
        corpo: null,
        referencia: "conteudos/c-video/arquivo",
        tamanho: 1024,
      }),
    ]);

    render(<TelaDeAutoria />);
    const usuario = await abrirBlocoDeConteudo();
    await usuario.click(await screen.findByRole("button", { name: /^corrigir$/i }));

    const formulario = await screen.findByLabelText(/correção do conteúdo da missão/i);
    expect(within(formulario).queryByLabelText(/tipo de conteúdo/i)).not.toBeInTheDocument();
    expect(within(formulario).queryByLabelText(/^arquivo$/i)).not.toBeInTheDocument();
    expect(
      within(formulario).getByText(/remova este conteúdo e cadastre outro/i),
    ).toBeInTheDocument();
  });

  it("guarda o rascunho por conteúdo, e a edição de um não invade a do outro", async () => {
    // Design — decisão 8: a chave do rascunho, indexada só pela missão,
    // sobrescrevia um texto com o outro.
    montarComConteudos([
      conteudo({ id: "c1", corpo: "Primeiro trecho da missão." }),
      conteudo({ id: "c2", ordem: 2, corpo: "Segundo trecho da missão." }),
    ]);

    render(<TelaDeAutoria />);
    const usuario = await abrirBlocoDeConteudo();
    const secao = await screen.findByLabelText(/conteúdo de primeira missão/i);
    const [corrigirPrimeiro, corrigirSegundo] = within(secao).getAllByRole("button", {
      name: /^corrigir$/i,
    });

    await usuario.click(corrigirPrimeiro);
    await usuario.type(await screen.findByLabelText(/texto da missão/i), " Rascunho um.");
    await usuario.click(screen.getByRole("button", { name: /cancelar/i }));

    await usuario.click(corrigirSegundo);

    const campoDoSegundo = await screen.findByLabelText(/texto da missão/i);
    expect(campoDoSegundo).toHaveValue("Segundo trecho da missão.");
  });

  it("remove o conteúdo e deixa de apresentá-lo", async () => {
    montarComConteudos([
      conteudo({ id: "c1", corpo: "Primeiro trecho da missão." }),
      conteudo({ id: "c2", ordem: 2, corpo: "Segundo trecho da missão." }),
    ]);
    const remover = vi.spyOn(trilhasApi, "removerConteudo").mockResolvedValue(undefined);

    render(<TelaDeAutoria />);
    const usuario = await abrirBlocoDeConteudo();
    const secao = await screen.findByLabelText(/conteúdo de primeira missão/i);
    await usuario.click(within(secao).getAllByRole("button", { name: /^remover$/i })[0]);

    await waitFor(() => expect(remover).toHaveBeenCalledWith("c1", "token-do-mestre"));
    await waitFor(() =>
      expect(screen.queryByText("Primeiro trecho da missão.")).not.toBeInTheDocument(),
    );
    expect(screen.getByText("Segundo trecho da missão.")).toBeInTheDocument();
  });

  it("move o conteúdo na lista e apresenta a nova ordem", async () => {
    montarComConteudos([
      conteudo({ id: "c1", corpo: "Primeiro trecho da missão." }),
      conteudo({ id: "c2", ordem: 2, corpo: "Segundo trecho da missão." }),
    ]);
    const mover = vi
      .spyOn(trilhasApi, "moverConteudo")
      .mockResolvedValue(conteudo({ id: "c2", ordem: 1, corpo: "Segundo trecho da missão." }));

    render(<TelaDeAutoria />);
    const usuario = await abrirBlocoDeConteudo();
    const secao = await screen.findByLabelText(/conteúdo de primeira missão/i);
    await usuario.click(within(secao).getAllByRole("button", { name: /^subir$/i })[1]);

    await waitFor(() => expect(mover).toHaveBeenCalledWith("c2", "cima", "token-do-mestre"));
    const linhas = within(await screen.findByLabelText(/conteúdo de primeira missão/i))
      .getAllByRole("listitem")
      .map((linha) => linha.textContent ?? "");
    expect(linhas[0]).toContain("Segundo trecho da missão.");
    expect(linhas[1]).toContain("Primeiro trecho da missão.");
  });

  it("apresenta o motivo que o núcleo declarou na recusa", async () => {
    // Invariante 25 do documento 99: erro de camada nunca se disfarça de
    // recusa do domínio, e a recusa do domínio chega com o motivo.
    montarComConteudos([conteudo({ id: "c1", corpo: "Primeiro trecho da missão." })]);
    vi.spyOn(trilhasApi, "removerConteudo").mockRejectedValue(
      new ErroDaApi(403, {
        codigo: "permissao_negada",
        mensagem: "Este conteúdo não é da sua trilha.",
      }),
    );

    render(<TelaDeAutoria />);
    const usuario = await abrirBlocoDeConteudo();
    await usuario.click(await screen.findByRole("button", { name: /^remover$/i }));

    expect(await screen.findByText("Este conteúdo não é da sua trilha.")).toBeInTheDocument();
  });

  it("corrige e remove em trilha já publicada", async () => {
    // Decisão do fundador de 2026-10-27: em qualquer situação da trilha.
    montarComConteudos(
      [
        conteudo({ id: "c1", corpo: "Primeiro trecho da missão." }),
        conteudo({ id: "c2", ordem: 2, corpo: "Segundo trecho da missão." }),
      ],
      "publicada",
    );
    const corrigir = vi
      .spyOn(trilhasApi, "corrigirConteudo")
      .mockResolvedValue(conteudo({ id: "c1", corpo: "Corpo corrigido." }));
    const remover = vi.spyOn(trilhasApi, "removerConteudo").mockResolvedValue(undefined);

    render(<TelaDeAutoria />);
    const usuario = await abrirBlocoDeConteudo();
    const secao = await screen.findByLabelText(/conteúdo de primeira missão/i);

    await usuario.click(within(secao).getAllByRole("button", { name: /^remover$/i })[1]);
    await waitFor(() => expect(remover).toHaveBeenCalledWith("c2", "token-do-mestre"));

    await usuario.click(
      within(await screen.findByLabelText(/conteúdo de primeira missão/i)).getByRole(
        "button",
        { name: /^corrigir$/i },
      ),
    );
    await usuario.click(await screen.findByRole("button", { name: /salvar correção/i }));

    await waitFor(() => expect(corrigir).toHaveBeenCalled());
  });
});

describe("correção e remoção da atividade (RF-09-127, RF-09-128)", () => {
  function semFato(): trilhasApi.FatosDaAtividade {
    return {
      resultados: 0,
      producoes: 0,
      partidas_de_quiz: 0,
      partidas_abertas: 0,
      ocorrencias_de_conduta: 0,
      equipes_com_ela_corrente: 0,
    };
  }

  async function abrirBlocoDeAtividades(atividades: AtividadeDaMissao[]) {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missao({ atividades })] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(turmasApi, "listarMinhasTurmas").mockResolvedValue(
      minhasTurmas({ itens: [aula()] }),
    );
    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await usuario.click(await screen.findByText("Atividades"));
    return usuario;
  }

  it("a linha da atividade nomeia modalidade e formato em português", async () => {
    await abrirBlocoDeAtividades([
      atividade({ modalidade: "em_equipe_com_familiar", formato: "on_line_assincrona" }),
    ]);

    expect(
      await screen.findByText(/em equipe com familiar \/ on-line assíncrona/i),
    ).toBeInTheDocument();
    expect(screen.queryByText(/em_equipe_com_familiar/)).not.toBeInTheDocument();
  });

  it("o formulário de correção abre preenchido e não oferece a natureza", async () => {
    const usuario = await abrirBlocoDeAtividades([atividade()]);

    await usuario.click(await screen.findByRole("button", { name: /^corrigir$/i }));

    expect(screen.getByLabelText(/^título$/i)).toHaveValue("Montagem do robô");
    expect(screen.getByLabelText(/modalidade/i)).toHaveValue("individual");
    expect(screen.getByLabelText(/formato/i)).toHaveValue("presencial");
    expect(screen.getByLabelText(/produção esperada/i)).toHaveValue(
      "Construir o próprio robô.",
    );
    expect(screen.queryByLabelText(/^natureza$/i)).not.toBeInTheDocument();
    expect(screen.getByText(/a natureza não se corrige/i)).toBeInTheDocument();
  });

  it("o Mestre corrige o título da atividade", async () => {
    const corrigirEspiado = vi
      .spyOn(trilhasApi, "corrigirAtividade")
      .mockResolvedValue(atividade({ titulo: "Montagem da ponte" }));
    const usuario = await abrirBlocoDeAtividades([atividade()]);

    await usuario.click(await screen.findByRole("button", { name: /^corrigir$/i }));
    await usuario.clear(screen.getByLabelText(/^título$/i));
    await usuario.type(screen.getByLabelText(/^título$/i), "Montagem da ponte");
    await usuario.click(screen.getByRole("button", { name: /gravar correção/i }));

    await waitFor(() => expect(corrigirEspiado).toHaveBeenCalled());
    const entrada = corrigirEspiado.mock.calls[0][1];
    expect(entrada.titulo).toBe("Montagem da ponte");
    expect(entrada).not.toHaveProperty("natureza");
    expect(entrada).not.toHaveProperty("aula_id");
    expect(await screen.findByText(/montagem da ponte/i)).toBeInTheDocument();
  });

  it("levar o formato para fora do presencial avisa sobre a aula", async () => {
    const usuario = await abrirBlocoDeAtividades([atividade({ aula_id: "aula-1" })]);

    await usuario.click(await screen.findByRole("button", { name: /^corrigir$/i }));
    await usuario.selectOptions(screen.getByLabelText(/formato/i), "on_line_assincrona");

    expect(
      await screen.findByText(/a aula declarada nela deixa de valer/i),
    ).toBeInTheDocument();
  });

  it("a recusa do núcleo aponta o campo na correção", async () => {
    vi.spyOn(trilhasApi, "corrigirAtividade").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem: "Atividade exige um título.",
        campo: "titulo",
      }),
    );
    const usuario = await abrirBlocoDeAtividades([atividade()]);

    await usuario.click(await screen.findByRole("button", { name: /^corrigir$/i }));
    await usuario.click(screen.getByRole("button", { name: /gravar correção/i }));

    expect(await screen.findByText(/atividade exige um título/i)).toBeInTheDocument();
  });

  it("a confirmação diz quantos fatos apontam antes de remover", async () => {
    vi.spyOn(trilhasApi, "fatosDaAtividade").mockResolvedValue({
      ...semFato(),
      resultados: 2,
    });
    const removerEspiado = vi.spyOn(trilhasApi, "removerAtividade").mockResolvedValue();
    const usuario = await abrirBlocoDeAtividades([atividade()]);

    await usuario.click(await screen.findByRole("button", { name: /^remover$/i }));

    expect(
      await screen.findByText(/2 resultados lançados seguem apontando/i),
    ).toBeInTheDocument();
    expect(removerEspiado).not.toHaveBeenCalled();

    await usuario.click(screen.getByRole("button", { name: /confirmar remoção/i }));
    await waitFor(() =>
      expect(removerEspiado).toHaveBeenCalledWith("atividade-1", "token-do-mestre"),
    );
  });

  it("atividade sem fato algum é removida direto da confirmação", async () => {
    vi.spyOn(trilhasApi, "fatosDaAtividade").mockResolvedValue(semFato());
    vi.spyOn(trilhasApi, "removerAtividade").mockResolvedValue();
    const usuario = await abrirBlocoDeAtividades([atividade()]);

    await usuario.click(await screen.findByRole("button", { name: /^remover$/i }));
    expect(
      await screen.findByText(/nenhum fato aponta para esta atividade/i),
    ).toBeInTheDocument();
    await usuario.click(screen.getByRole("button", { name: /confirmar remoção/i }));

    await waitFor(() =>
      expect(screen.queryByText(/montagem do robô/i)).not.toBeInTheDocument(),
    );
  });

  it("a contagem não é buscada ao abrir a tela da trilha", async () => {
    const fatosEspiado = vi.spyOn(trilhasApi, "fatosDaAtividade").mockResolvedValue(semFato());
    await abrirBlocoDeAtividades([atividade()]);

    expect(await screen.findByRole("button", { name: /^remover$/i })).toBeInTheDocument();
    expect(fatosEspiado).not.toHaveBeenCalled();
  });

  it("partida aberta é recusada em linguagem simples", async () => {
    vi.spyOn(trilhasApi, "fatosDaAtividade").mockResolvedValue({
      ...semFato(),
      partidas_de_quiz: 1,
      partidas_abertas: 1,
    });
    vi.spyOn(trilhasApi, "removerAtividade").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem:
          "Corre uma partida de quiz aberta sobre esta atividade. Encerre a partida antes de removê-la.",
        campo: "atividade_id",
      }),
    );
    const usuario = await abrirBlocoDeAtividades([atividade()]);

    await usuario.click(await screen.findByRole("button", { name: /^remover$/i }));
    await usuario.click(await screen.findByRole("button", { name: /confirmar remoção/i }));

    expect(
      await screen.findByText(/encerre a partida antes de removê-la/i),
    ).toBeInTheDocument();
    expect(screen.getByText(/montagem do robô/i)).toBeInTheDocument();
  });
});

// ---------------------------------------------------------------------------
// A declaração do prático: forma de comprovação, critério de aceite e título
// curto (`RF-09-129` a `RF-09-131`, `RN-09-50`, `RN-09-51`).
// ---------------------------------------------------------------------------

const CRITERIO_DE_ACEITE =
  "Em foto ou vídeo não deve aparecer o rosto da criança, só a produção.";

function missaoComPratico(sobrescreve: Partial<MissaoDaTrilha> = {}): MissaoDaTrilha {
  return missao({
    tipo_do_desafio_de_desbloqueio: "pratico",
    desafio_de_desbloqueio_enunciado: "Monte o robô e mostre ao Mestre.",
    desafio_pratico_atividade_id: "atividade-1",
    atividades: [ATIVIDADE_DO_PRATICO],
    perguntas_do_desbloqueio: [],
    desafio_pratico_forma_de_comprovacao: "video",
    desafio_pratico_criterio_de_aceite: CRITERIO_DE_ACEITE,
    desafio_pratico_titulo_curto: "Robô de sucata",
    ...sobrescreve,
  });
}

async function abrirDesafio(missaoDaBancada: MissaoDaTrilha) {
  configurarSessao();
  vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
    trilha({ missoes: [missaoDaBancada] }),
  ]);
  vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
    itens: [],
    proximo_cursor: null,
  });

  render(<TelaDeAutoria />);
  const usuario = await abrirMissao();
  // A sondagem chama o bloco pelo nome dela, nunca "desbloqueio"
  // (`RN-09-30`).
  // A sondagem aparece duas vezes na bancada — a etiqueta da linha da missão
  // e o título do bloco recolhível —, e é o bloco que se abre.
  const titulosDoBloco = await screen.findAllByText(
    missaoDaBancada.e_sondagem ? "Sondagem" : "Desafio de desbloqueio",
  );
  await usuario.click(titulosDoBloco[titulosDoBloco.length - 1]);
  return usuario;
}

describe("declaração do prático (RF-09-129, RF-09-130, RF-09-131, RN-09-50, RN-09-51)", () => {
  it("os três campos aparecem ao escolher o prático e saem ao escolher o quiz", async () => {
    const usuario = await abrirDesafio(missao());

    expect(screen.queryByLabelText(/forma de comprovação aceita/i)).not.toBeInTheDocument();

    await usuario.click(await screen.findByRole("radio", { name: /desafio prático/i }));

    expect(screen.getByLabelText(/forma de comprovação aceita/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/critério de aceite/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/título curto/i)).toBeInTheDocument();

    await usuario.click(screen.getByRole("radio", { name: /^quiz$/i }));

    expect(screen.queryByLabelText(/forma de comprovação aceita/i)).not.toBeInTheDocument();
    expect(screen.queryByLabelText(/critério de aceite/i)).not.toBeInTheDocument();
    expect(screen.queryByLabelText(/título curto/i)).not.toBeInTheDocument();
  });

  it("a sondagem não apresenta os campos do prático (RF-09-81)", async () => {
    await abrirDesafio(missao({ e_sondagem: true }));

    await screen.findByText(/essa sondagem abre a trilha/i);
    expect(screen.queryByRole("radio", { name: /desafio prático/i })).not.toBeInTheDocument();
    expect(screen.queryByLabelText(/forma de comprovação aceita/i)).not.toBeInTheDocument();
    expect(screen.queryByLabelText(/título curto/i)).not.toBeInTheDocument();
  });

  it("declara o prático com forma, critério e título curto", async () => {
    const declararEspiado = vi
      .spyOn(trilhasApi, "declararDesafioDeDesbloqueio")
      .mockResolvedValue(missaoComPratico());
    const usuario = await abrirDesafio(missao({ atividades: [ATIVIDADE_DO_PRATICO] }));

    await usuario.click(await screen.findByRole("radio", { name: /desafio prático/i }));
    await usuario.selectOptions(
      screen.getByLabelText(/atividade que é o desafio prático/i),
      "atividade-1",
    );
    await usuario.selectOptions(
      screen.getByLabelText(/forma de comprovação aceita/i),
      "video",
    );
    await usuario.type(screen.getByLabelText(/critério de aceite/i), CRITERIO_DE_ACEITE);
    await usuario.type(screen.getByLabelText(/título curto/i), "Robô de sucata");
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    await waitFor(() => expect(declararEspiado).toHaveBeenCalled());
    expect(declararEspiado).toHaveBeenCalledWith(
      "missao-1",
      expect.objectContaining({
        tipo: "pratico",
        atividade_do_pratico_id: "atividade-1",
        forma_de_comprovacao: "video",
        criterio_de_aceite: CRITERIO_DE_ACEITE,
        titulo_curto: "Robô de sucata",
      }),
      "token-do-mestre",
    );
  });

  it("o quiz é declarado com os três campos nulos", async () => {
    const declararEspiado = vi
      .spyOn(trilhasApi, "declararDesafioDeDesbloqueio")
      .mockResolvedValue(missao({ tipo_do_desafio_de_desbloqueio: "quiz" }));
    const usuario = await abrirDesafio(missao());

    await usuario.type(screen.getByLabelText(/^enunciado da pergunta 1$/i), "Quanto é 1 + 1?");
    await usuario.type(screen.getByLabelText(/^alternativa 1 da pergunta 1$/i), "1");
    await usuario.type(screen.getByLabelText(/^alternativa 2 da pergunta 1$/i), "2");
    await usuario.type(screen.getByLabelText(/^alternativa 3 da pergunta 1$/i), "3");
    await usuario.type(screen.getByLabelText(/^alternativa 4 da pergunta 1$/i), "4");
    await usuario.click(
      screen.getByRole("radio", { name: /alternativa 2 da pergunta 1 é a correta/i }),
    );
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    await waitFor(() => expect(declararEspiado).toHaveBeenCalled());
    expect(declararEspiado).toHaveBeenCalledWith(
      "missao-1",
      expect.objectContaining({
        tipo: "quiz",
        forma_de_comprovacao: null,
        criterio_de_aceite: null,
        titulo_curto: null,
      }),
      "token-do-mestre",
    );
  });

  it("o prático declarado reabre com os três campos preenchidos", async () => {
    await abrirDesafio(missaoComPratico());

    expect(
      await screen.findByDisplayValue("Monte o robô e mostre ao Mestre."),
    ).toBeInTheDocument();
    expect(screen.getByLabelText(/forma de comprovação aceita/i)).toHaveValue("video");
    expect(screen.getByLabelText(/critério de aceite/i)).toHaveValue(CRITERIO_DE_ACEITE);
    expect(screen.getByLabelText(/título curto/i)).toHaveValue("Robô de sucata");
    expect(
      screen.queryByText(/ainda não tem desafio de desbloqueio/i),
    ).not.toBeInTheDocument();
  });

  it("o prático declarado antes da exigência abre para ser completado (RN-09-50)", async () => {
    await abrirDesafio(
      missaoComPratico({
        desafio_pratico_forma_de_comprovacao: null,
        desafio_pratico_criterio_de_aceite: null,
        desafio_pratico_titulo_curto: null,
      }),
    );

    expect(
      await screen.findByDisplayValue("Monte o robô e mostre ao Mestre."),
    ).toBeInTheDocument();
    expect(screen.getByLabelText(/critério de aceite/i)).toHaveValue("");
    expect(screen.getByLabelText(/título curto/i)).toHaveValue("");
    expect(
      screen.queryByText(/ainda não tem desafio de desbloqueio/i),
    ).not.toBeInTheDocument();
  });

  it("a tela diz o teto do título curto e o limita (RN-09-51)", async () => {
    const usuario = await abrirDesafio(missao());

    await usuario.click(await screen.findByRole("radio", { name: /desafio prático/i }));

    expect(screen.getByText(/no máximo 60 caracteres/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/título curto/i)).toHaveAttribute("maxLength", "60");
    // O título curto é o da vitrine: a tela diz onde ele vai aparecer
    // (`RF-09-131`).
    expect(screen.getByText(/vitrine exibe ao lado do nick/i)).toBeInTheDocument();
  });

  it("a tela oferece as seis formas pelo nome, sem o Mestre digitar nenhuma", async () => {
    const usuario = await abrirDesafio(missao());

    await usuario.click(await screen.findByRole("radio", { name: /desafio prático/i }));

    const forma = screen.getByLabelText(/forma de comprovação aceita/i);
    expect(
      Array.from(forma.querySelectorAll("option")).map((opcao) => opcao.textContent),
    ).toEqual(["Texto", "Imagem", "Áudio", "Vídeo", "Arquivo", "Link externo"]);
    // O que o Guerreiro(a) vai poder entregar, dito na tela (`RF-09-129`).
    expect(screen.getByText(/vai poder entregar como comprovação/i)).toBeInTheDocument();
  });

  it("a recusa do núcleo chega ao Mestre com o motivo, sem limpar o que ele escreveu", async () => {
    vi.spyOn(trilhasApi, "declararDesafioDeDesbloqueio").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem: "Desafio prático exige o critério de aceite.",
        campo: "criterio_de_aceite",
      }),
    );
    const usuario = await abrirDesafio(missao({ atividades: [ATIVIDADE_DO_PRATICO] }));

    await usuario.click(await screen.findByRole("radio", { name: /desafio prático/i }));
    await usuario.selectOptions(
      screen.getByLabelText(/atividade que é o desafio prático/i),
      "atividade-1",
    );
    await usuario.type(screen.getByLabelText(/título curto/i), "Robô de sucata");
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    expect(await screen.findByText(/exige o critério de aceite/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/atividade que é o desafio prático/i)).toHaveValue(
      "atividade-1",
    );
    expect(screen.getByLabelText(/título curto/i)).toHaveValue("Robô de sucata");
  });

  it("o prático marca uma atividade da missão, sem a em equipe on-line (RF-09-155, RN-09-70)", async () => {
    const usuario = await abrirDesafio(
      missao({
        atividades: [
          ATIVIDADE_DO_PRATICO,
          atividade({
            id: "atividade-2",
            titulo: "Robô em grupo pela internet",
            modalidade: "em_equipe",
            formato: "on_line_assincrona",
          }),
        ],
      }),
    );

    await usuario.click(await screen.findByRole("radio", { name: /desafio prático/i }));
    const escolha = screen.getByLabelText(/atividade que é o desafio prático/i);
    expect(
      Array.from(escolha.querySelectorAll("option")).map((opcao) => opcao.textContent),
    ).toEqual(["Escolha a atividade", "Monte o robô e mostre ao Mestre."]);
    expect(screen.getByText(/o ponto é o da atividade/i)).toBeInTheDocument();
  });

  it("sem atividade escolhida o prático não é declarado", async () => {
    const declararEspiado = vi.spyOn(trilhasApi, "declararDesafioDeDesbloqueio");
    const usuario = await abrirDesafio(missao({ atividades: [ATIVIDADE_DO_PRATICO] }));

    await usuario.click(await screen.findByRole("radio", { name: /desafio prático/i }));
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    expect(await screen.findByText(/escolha a atividade da missão/i)).toBeInTheDocument();
    expect(declararEspiado).not.toHaveBeenCalled();
  });

  it("o prático legado, sem atividade marcada, é sinalizado (RN-09-69)", async () => {
    await abrirDesafio(
      missaoComPratico({
        desafio_pratico_atividade_id: null,
        atividades: [ATIVIDADE_DO_PRATICO],
      }),
    );

    expect(await screen.findByText(/anterior à regra nova/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/atividade que é o desafio prático/i)).toHaveValue("");
  });

  it("a pré-visualização mostra a forma e o critério do prático (RF-09-25)", async () => {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
      trilha({ missoes: [missaoComPratico()] }),
    ]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });

    render(<TelaDeAutoria />);
    const usuario = await abrirMissao();
    await usuario.click(await screen.findByRole("button", { name: /pré-visualizar missão/i }));

    const preVisualizacao = await screen.findByRole("region", {
      name: /pré-visualização de primeira missão/i,
    });
    expect(within(preVisualizacao).getByText(/comprovação em vídeo/i)).toBeInTheDocument();
    expect(within(preVisualizacao).getByText(CRITERIO_DE_ACEITE)).toBeInTheDocument();
  });
});

describe("correção, movimento e exclusão da missão (RF-09-136 a RF-09-139)", () => {
  async function abrirTrilha(dados: TrilhaDoMestre) {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([dados]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(turmasApi, "listarMinhasTurmas").mockResolvedValue(
      minhasTurmas({ itens: [aula()] }),
    );
    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await screen.findByLabelText("Missões da trilha");
    return usuario;
  }

  function linhaDa(titulo: string): HTMLElement {
    const item = within(screen.getByLabelText("Missões da trilha"))
      .getByText(titulo, { selector: ".lista-de-missoes__titulo" })
      .closest("li");
    if (!item) throw new Error(`Linha de ${titulo} não encontrada`);
    return item as HTMLElement;
  }

  // O controle de mostrar e ocultar da missão inteira, pelo título da linha
  // recolhida — os blocos internos da missão também dizem "Mostrar".
  function controleDaMissao(tituloDaLinha: string): HTMLElement {
    const controle = screen.getByText(tituloDaLinha).closest("summary");
    if (!controle) throw new Error(`Controle de ${tituloDaLinha} não encontrado`);
    return controle as HTMLElement;
  }

  function correcao(
    missaoCorrigida: MissaoDaTrilha,
    situacao = "rascunho",
    motivo: string | null = null,
  ): trilhasApi.CorrecaoDaMissao {
    return {
      missao: missaoCorrigida,
      situacao_da_trilha: situacao,
      motivo_da_situacao: motivo,
    };
  }

  it("corrige o título pela linha da missão, sem oferecer a posição", async () => {
    const corrigir = vi
      .spyOn(trilhasApi, "corrigirMissao")
      .mockResolvedValue(correcao(missao({ titulo: "Título certo" })));
    const usuario = await abrirTrilha(trilha({ missoes: [missao()] }));

    await usuario.click(
      within(linhaDa("Primeira missão")).getByRole("button", { name: /corrigir missão/i }),
    );
    const formulario = screen.getByRole("form", { name: /corrigir a missão/i });
    expect(within(formulario).getByLabelText(/^título$/i)).toHaveValue("Primeira missão");
    expect(within(formulario).queryByLabelText(/posição/i)).not.toBeInTheDocument();

    await usuario.clear(within(formulario).getByLabelText(/^título$/i));
    await usuario.type(within(formulario).getByLabelText(/^título$/i), "Título certo");
    await usuario.click(within(formulario).getByRole("button", { name: /gravar correção/i }));

    await waitFor(() =>
      expect(corrigir).toHaveBeenCalledWith(
        "missao-1",
        expect.objectContaining({ titulo: "Título certo" }),
        "token-do-mestre",
      ),
    );
    expect(await screen.findByText("Título certo")).toBeInTheDocument();
  });

  it("a correção da etapa leva a missão para a página da etapa nova", async () => {
    vi.spyOn(trilhasApi, "corrigirMissao").mockResolvedValue(
      correcao(missao({ etapa_do_ciclo: "marcos" })),
    );
    const usuario = await abrirTrilha(trilha({ missoes: [missao()] }));

    await usuario.click(
      within(linhaDa("Primeira missão")).getByRole("button", { name: /corrigir missão/i }),
    );
    await usuario.selectOptions(screen.getByLabelText(/etapa do ciclo/i), "marcos");
    await usuario.click(screen.getByRole("button", { name: /gravar correção/i }));

    await waitFor(() => expect(screen.queryByText("Primeira missão")).not.toBeInTheDocument());
    await usuario.click(screen.getByRole("button", { name: /^marcos \(1\)$/i }));
    expect(await screen.findByText("Primeira missão")).toBeInTheDocument();
  });

  it("subir reordena a lista pela ordem que o núcleo gravou", async () => {
    const primeira = missao({ id: "m1", titulo: "Primeira missão", posicao: 1 });
    const segunda = missao({ id: "m2", titulo: "Segunda missão", posicao: 2 });
    const mover = vi.spyOn(trilhasApi, "moverMissao").mockResolvedValue({
      missoes: [
        { ...segunda, posicao: 1 },
        { ...primeira, posicao: 2 },
      ],
    });
    const usuario = await abrirTrilha(trilha({ missoes: [primeira, segunda] }));

    // Com duas missões na etapa, cada uma nasce recolhida (`RF-09-142`).
    await usuario.click(controleDaMissao("2. Segunda missão"));
    await usuario.click(
      within(linhaDa("Segunda missão")).getByRole("button", { name: /^subir$/i }),
    );

    await waitFor(() => expect(mover).toHaveBeenCalledWith("m2", "cima", "token-do-mestre"));
    await waitFor(() => {
      const titulos = within(screen.getByLabelText("Missões da trilha"))
        .getAllByText(/^(Primeira|Segunda) missão$/, { selector: ".lista-de-missoes__titulo" })
        .map((elemento) => elemento.textContent);
      expect(titulos).toEqual(["Segunda missão", "Primeira missão"]);
    });
  });

  it("etapa com várias missões nasce com todas recolhidas (RF-09-142)", async () => {
    await abrirTrilha(
      trilha({
        missoes: [
          missao({ id: "m1", titulo: "Primeira missão", posicao: 1 }),
          missao({ id: "m2", titulo: "Segunda missão", posicao: 2, obrigatoria: false }),
        ],
      }),
    );

    expect(screen.getByText("1. Primeira missão")).toBeInTheDocument();
    expect(screen.getByText("2. Segunda missão")).toBeInTheDocument();
    expect(screen.getByText(/^Opcional · Dificuldade/)).toBeInTheDocument();
    expect(within(controleDaMissao("1. Primeira missão")).getByText("Mostrar")).toBeVisible();
    expect(within(controleDaMissao("2. Segunda missão")).getByText("Mostrar")).toBeVisible();
    expect(screen.queryByRole("button", { name: /corrigir missão/i })).not.toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: /pré-visualizar missão/i }),
    ).not.toBeInTheDocument();
  });

  it("mostrar abre só a missão escolhida e o controle passa a ocultar (RF-09-142)", async () => {
    const usuario = await abrirTrilha(
      trilha({
        missoes: [
          missao({ id: "m1", titulo: "Primeira missão", posicao: 1 }),
          missao({ id: "m2", titulo: "Segunda missão", posicao: 2 }),
        ],
      }),
    );

    await usuario.click(controleDaMissao("2. Segunda missão"));

    expect(
      within(linhaDa("Segunda missão")).getByRole("button", { name: /corrigir missão/i }),
    ).toBeInTheDocument();
    expect(
      within(controleDaMissao("2. Segunda missão")).getByText("Ocultar"),
    ).toBeInTheDocument();
    expect(
      within(linhaDa("Primeira missão")).queryByRole("button", { name: /corrigir missão/i }),
    ).not.toBeInTheDocument();
    expect(
      within(controleDaMissao("1. Primeira missão")).getByText("Mostrar"),
    ).toBeInTheDocument();
  });

  it("etapa com uma só missão fica aberta, sem mostrar e ocultar da missão (RF-09-142)", async () => {
    await abrirTrilha(trilha({ missoes: [missao()] }));

    expect(screen.queryByText("1. Primeira missão")).not.toBeInTheDocument();
    expect(
      within(linhaDa("Primeira missão")).getByRole("button", { name: /corrigir missão/i }),
    ).toBeInTheDocument();
  });

  it("a linha recolhida declara a sondagem (RF-09-142)", async () => {
    await abrirTrilha(
      trilha({
        missoes: [
          missao({ id: "m1", titulo: "Sondagem inicial", posicao: 1, e_sondagem: true }),
          missao({ id: "m2", titulo: "Segunda missão", posicao: 2 }),
        ],
      }),
    );

    expect(screen.getByText(/^Sondagem · Obrigatória · Dificuldade/)).toBeInTheDocument();
  });

  it("a recusa do movimento aparece com o motivo do núcleo", async () => {
    vi.spyOn(trilhasApi, "moverMissao").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "validacao",
        mensagem: "A missão de sondagem abre a trilha e fica na primeira posição.",
        campo: "direcao",
      }),
    );
    const usuario = await abrirTrilha(
      trilha({ missoes: [missao({ e_sondagem: true, titulo: "Sondagem" })] }),
    );

    await usuario.click(
      within(linhaDa("Sondagem")).getByRole("button", { name: /^descer$/i }),
    );

    expect(
      await screen.findByText(
        /a missão de sondagem abre a trilha e fica na primeira posição/i,
      ),
    ).toBeInTheDocument();
  });

  it("avisa antes de desmarcar a sondagem da trilha publicada, e desistir não grava", async () => {
    const motivo =
      'A correção da missão "Sondagem" deixou a trilha sem a missão de sondagem. Corrija e publique de novo.';
    const corrigir = vi
      .spyOn(trilhasApi, "corrigirMissao")
      .mockResolvedValue(
        correcao(missao({ titulo: "Sondagem", e_sondagem: false }), "despublicada", motivo),
      );
    const usuario = await abrirTrilha(
      trilha({
        situacao: "publicada",
        missoes: [missao({ titulo: "Sondagem", e_sondagem: true })],
      }),
    );

    await usuario.click(
      within(linhaDa("Sondagem")).getByRole("button", { name: /corrigir missão/i }),
    );
    await usuario.click(screen.getByLabelText(/missão de sondagem que abre a trilha/i));
    await usuario.click(screen.getByRole("button", { name: /gravar correção/i }));

    expect(await screen.findByText(/sai do ar ao gravar/i)).toBeInTheDocument();
    expect(corrigir).not.toHaveBeenCalled();

    await usuario.click(screen.getByRole("button", { name: /voltar sem gravar/i }));
    expect(corrigir).not.toHaveBeenCalled();

    await usuario.click(screen.getByRole("button", { name: /gravar correção/i }));
    await usuario.click(
      await screen.findByRole("button", { name: /confirmar e tirar a trilha do ar/i }),
    );

    await waitFor(() => expect(corrigir).toHaveBeenCalledTimes(1));
    expect(await screen.findByText(motivo)).toBeInTheDocument();
    expect(screen.queryByText(/admin/i)).not.toBeInTheDocument();
  });

  it("a correção comum de trilha publicada não pede confirmação", async () => {
    const corrigir = vi
      .spyOn(trilhasApi, "corrigirMissao")
      .mockResolvedValue(correcao(missao({ nivel_de_dificuldade: 3 }), "publicada"));
    const usuario = await abrirTrilha(trilha({ situacao: "publicada", missoes: [missao()] }));

    await usuario.click(
      within(linhaDa("Primeira missão")).getByRole("button", { name: /corrigir missão/i }),
    );
    await usuario.click(screen.getByRole("button", { name: /gravar correção/i }));

    await waitFor(() => expect(corrigir).toHaveBeenCalledTimes(1));
    expect(screen.queryByText(/sai do ar ao gravar/i)).not.toBeInTheDocument();
  });

  function exclusao(
    missoes: MissaoDaTrilha[] = [],
    situacao = "rascunho",
    motivo: string | null = null,
  ): trilhasApi.ExclusaoDaMissao {
    return { missoes, situacao_da_trilha: situacao, motivo_da_situacao: motivo };
  }

  it("excluir pede confirmação, e manter não chama o núcleo (RF-09-138)", async () => {
    const excluir = vi.spyOn(trilhasApi, "excluirMissao").mockResolvedValue(exclusao());
    const usuario = await abrirTrilha(trilha({ missoes: [missao()] }));

    await usuario.click(
      within(linhaDa("Primeira missão")).getByRole("button", { name: /excluir missão/i }),
    );
    expect(screen.getByRole("alert")).toHaveTextContent(/fica guardado/i);
    expect(screen.getByRole("alert")).not.toHaveTextContent(/sai do ar/i);

    await usuario.click(screen.getByRole("button", { name: /manter missão/i }));
    expect(excluir).not.toHaveBeenCalled();
    expect(screen.getByText("Primeira missão")).toBeInTheDocument();
  });

  it("confirmar tira a missão e sobe as seguintes (RF-09-138, RN-09-58)", async () => {
    const primeira = missao({ id: "m1", titulo: "Primeira missão", posicao: 1 });
    const segunda = missao({ id: "m2", titulo: "Segunda missão", posicao: 2 });
    const terceira = missao({ id: "m3", titulo: "Terceira missão", posicao: 3 });
    const excluir = vi
      .spyOn(trilhasApi, "excluirMissao")
      .mockResolvedValue(exclusao([{ ...terceira, posicao: 2 }]));
    const usuario = await abrirTrilha(trilha({ missoes: [primeira, segunda, terceira] }));

    await usuario.click(controleDaMissao("2. Segunda missão"));
    await usuario.click(
      within(linhaDa("Segunda missão")).getByRole("button", { name: /excluir missão/i }),
    );
    await usuario.click(screen.getByRole("button", { name: /confirmar exclusão/i }));

    await waitFor(() => expect(excluir).toHaveBeenCalledWith("m2", "token-do-mestre"));
    await waitFor(() => expect(screen.queryByText("Segunda missão")).not.toBeInTheDocument());
    expect(screen.getByText("2. Terceira missão")).toBeInTheDocument();
  });

  it("avisa que a trilha sai do ar ao excluir a sondagem ou a única coleta (RF-09-139)", async () => {
    const usuario = await abrirTrilha(
      trilha({
        situacao: "publicada",
        missoes: [
          missao({ id: "m1", titulo: "Sondagem", posicao: 1, e_sondagem: true }),
          missao({
            id: "m2",
            titulo: "Coleta",
            posicao: 2,
            desafios_de_coleta: [desafioDeColeta()],
          }),
          missao({ id: "m3", titulo: "Comum", posicao: 3 }),
        ],
      }),
    );

    await usuario.click(controleDaMissao("1. Sondagem"));
    await usuario.click(
      within(linhaDa("Sondagem")).getByRole("button", { name: /excluir missão/i }),
    );
    expect(screen.getByRole("alert")).toHaveTextContent(
      /sai do ar: fica faltando a missão de sondagem/i,
    );
    await usuario.click(screen.getByRole("button", { name: /manter missão/i }));

    await usuario.click(controleDaMissao("2. Coleta"));
    await usuario.click(
      within(linhaDa("Coleta")).getByRole("button", { name: /excluir missão/i }),
    );
    expect(screen.getByRole("alert")).toHaveTextContent(/fica faltando o desafio de coleta/i);
    await usuario.click(screen.getByRole("button", { name: /manter missão/i }));

    await usuario.click(controleDaMissao("3. Comum"));
    await usuario.click(
      within(linhaDa("Comum")).getByRole("button", { name: /excluir missão/i }),
    );
    expect(screen.getByRole("alert")).not.toHaveTextContent(/sai do ar/i);
  });

  it("a trilha despublicada pela exclusão aparece com o motivo (RN-09-59)", async () => {
    const motivo =
      'A exclusão da missão "Sondagem" deixou a trilha sem a missão de sondagem. Corrija e publique de novo.';
    vi.spyOn(trilhasApi, "excluirMissao").mockResolvedValue(
      exclusao([], "despublicada", motivo),
    );
    const usuario = await abrirTrilha(
      trilha({
        situacao: "publicada",
        missoes: [missao({ titulo: "Sondagem", e_sondagem: true })],
      }),
    );

    await usuario.click(
      within(linhaDa("Sondagem")).getByRole("button", { name: /excluir missão/i }),
    );
    await usuario.click(screen.getByRole("button", { name: /confirmar exclusão/i }));

    expect(await screen.findByText(motivo)).toBeInTheDocument();
  });

  it("a recusa por partida aberta mantém a missão e diz o motivo (RN-09-47)", async () => {
    vi.spyOn(trilhasApi, "excluirMissao").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "validacao",
        mensagem:
          "Corre uma partida de quiz aberta sobre uma atividade desta missão. Encerre a partida antes de excluí-la.",
        campo: "missao_id",
      }),
    );
    const usuario = await abrirTrilha(trilha({ missoes: [missao()] }));

    await usuario.click(
      within(linhaDa("Primeira missão")).getByRole("button", { name: /excluir missão/i }),
    );
    await usuario.click(screen.getByRole("button", { name: /confirmar exclusão/i }));

    expect(
      await screen.findByText(/encerre a partida antes de excluí-la/i),
    ).toBeInTheDocument();
    expect(screen.getByText("Primeira missão")).toBeInTheDocument();
  });
});

describe("materiais da missão (RF-09-140, RN-09-61)", () => {
  async function abrirTrilha(dados: TrilhaDoMestre) {
    configurarSessao();
    vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([dados]);
    vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({
      itens: [],
      proximo_cursor: null,
    });
    vi.spyOn(turmasApi, "listarMinhasTurmas").mockResolvedValue(
      minhasTurmas({ itens: [aula()] }),
    );
    render(<TelaDeAutoria />);
    const usuario = userEvent.setup();
    await usuario.click(await screen.findByText("Robô Educa"));
    await usuario.click(screen.getByRole("button", { name: /abrir/i }));
    await screen.findByLabelText("Missões da trilha");
    return usuario;
  }

  function linhaDa(titulo: string): HTMLElement {
    const item = within(screen.getByLabelText("Missões da trilha"))
      .getByText(titulo, { selector: ".lista-de-missoes__titulo" })
      .closest("li");
    if (!item) throw new Error(`Linha de ${titulo} não encontrada`);
    return item as HTMLElement;
  }

  it("acrescenta os materiais e os manda na criação da missão", async () => {
    const criar = vi.spyOn(trilhasApi, "criarMissao").mockResolvedValue(
      missao({
        id: "missao-2",
        titulo: "Robô de papel",
        posicao: 2,
        materiais: ["cola", "jumpers"],
      }),
    );
    const usuario = await abrirTrilha(trilha({ missoes: [missao()] }));

    await usuario.click(await screen.findByRole("button", { name: /nova missão/i }));
    const formulario = screen.getByRole("form", { name: /nova missão/i });
    await usuario.type(within(formulario).getByLabelText(/^título$/i), "Robô de papel");
    await usuario.selectOptions(within(formulario).getByLabelText(/obrigatoriedade/i), "sim");
    for (const nome of ["cola", "jumpers"]) {
      await usuario.type(within(formulario).getByLabelText(/novo material/i), nome);
      await usuario.click(
        within(formulario).getByRole("button", { name: /acrescentar material/i }),
      );
    }
    await usuario.click(
      within(formulario).getByRole("button", { name: /acrescentar missão/i }),
    );

    await waitFor(() =>
      expect(criar).toHaveBeenCalledWith(
        "trilha-1",
        expect.objectContaining({ materiais: ["cola", "jumpers"] }),
        "token-do-mestre",
      ),
    );
    expect(
      await within(linhaDa("Robô de papel")).findByText(
        /materiais para a aula: cola, jumpers/i,
      ),
    ).toBeInTheDocument();
  });

  it("item em branco não entra na lista", async () => {
    const usuario = await abrirTrilha(trilha({ missoes: [missao()] }));

    await usuario.click(await screen.findByRole("button", { name: /nova missão/i }));
    const formulario = screen.getByRole("form", { name: /nova missão/i });
    await usuario.type(within(formulario).getByLabelText(/novo material/i), "   ");
    await usuario.click(
      within(formulario).getByRole("button", { name: /acrescentar material/i }),
    );

    expect(
      within(formulario).queryByLabelText("Materiais declarados"),
    ).not.toBeInTheDocument();
  });

  it("a correção abre com os gravados, e remover manda a lista vazia", async () => {
    const corrigir = vi.spyOn(trilhasApi, "corrigirMissao").mockResolvedValue({
      missao: missao({ materiais: [] }),
      situacao_da_trilha: "rascunho",
      motivo_da_situacao: null,
    });
    const usuario = await abrirTrilha(trilha({ missoes: [missao({ materiais: ["papel"] })] }));

    expect(
      within(linhaDa("Primeira missão")).getByText(/materiais para a aula: papel/i),
    ).toBeInTheDocument();
    await usuario.click(
      within(linhaDa("Primeira missão")).getByRole("button", { name: /corrigir missão/i }),
    );
    const formulario = screen.getByRole("form", { name: /corrigir a missão/i });
    expect(within(formulario).getByLabelText("Materiais declarados")).toHaveTextContent(
      "papel",
    );

    await usuario.click(within(formulario).getByRole("button", { name: /remover papel/i }));
    await usuario.click(within(formulario).getByRole("button", { name: /gravar correção/i }));

    await waitFor(() =>
      expect(corrigir).toHaveBeenCalledWith(
        "missao-1",
        expect.objectContaining({ materiais: [] }),
        "token-do-mestre",
      ),
    );
  });

  it("a correção que não toca os materiais não os manda", async () => {
    const corrigir = vi.spyOn(trilhasApi, "corrigirMissao").mockResolvedValue({
      missao: missao({ titulo: "Outro título", materiais: ["papel"] }),
      situacao_da_trilha: "rascunho",
      motivo_da_situacao: null,
    });
    const usuario = await abrirTrilha(trilha({ missoes: [missao({ materiais: ["papel"] })] }));

    await usuario.click(
      within(linhaDa("Primeira missão")).getByRole("button", { name: /corrigir missão/i }),
    );
    const formulario = screen.getByRole("form", { name: /corrigir a missão/i });
    await usuario.click(within(formulario).getByRole("button", { name: /gravar correção/i }));

    await waitFor(() => expect(corrigir).toHaveBeenCalled());
    expect(corrigir.mock.calls[0][1]).not.toHaveProperty("materiais");
  });

  it("missão sem materiais não mostra o rótulo", async () => {
    await abrirTrilha(trilha({ missoes: [missao()] }));

    expect(
      within(linhaDa("Primeira missão")).queryByText(/materiais para a aula/i),
    ).not.toBeInTheDocument();
  });
});

// ---------------------------------------------------------------------------
// O kit que o prático apresenta (`RF-09-141`).
// ---------------------------------------------------------------------------

const KIT_DE_ROBOTICA: recursosApi.TipoDeRecurso = {
  id: "tipo-kit",
  nome: "Kit de robótica",
  natureza: "bem",
  unidade: "unidade",
  exige_comprovante: false,
  finalidade: "recompensa" as const,
  ativo: true,
  valor_em_moedas: "0",
  vigencia_inicio: "2026-01-01T00:00:00-03:00",
};

const RECOMPENSA_DO_KIT: recompensasApi.RecompensaDeMarco = {
  id: "recompensa-kit",
  trilha_id: "trilha-1",
  missao_id: "missao-1",
  tipo_de_recurso_id: "tipo-kit",
  quantidade: "1",
  autor_id: "mestre-1",
  registrado_em: "2026-11-01T10:00:00-03:00",
};

const KIT_DECLARADO = {
  recompensa_de_marco_id: "recompensa-kit",
  tipo_de_recurso_nome: "Kit de robótica",
};

async function abrirDesafioComKits(
  missaoDaVez: MissaoDaTrilha,
  recompensas: recompensasApi.RecompensaDeMarco[] = [RECOMPENSA_DO_KIT],
) {
  vi.spyOn(recursosApi, "listarTiposDeRecurso").mockResolvedValue([KIT_DE_ROBOTICA]);
  vi.spyOn(recompensasApi, "listarRecompensasDeMarco").mockResolvedValue(recompensas);
  return abrirDesafio(missaoDaVez);
}

describe("kit apresentado no prático (RF-09-141)", () => {
  it("oferece as recompensas da trilha pelo tipo e pelo marco, e grava o kit", async () => {
    const declararEspiado = vi
      .spyOn(trilhasApi, "declararDesafioDeDesbloqueio")
      .mockResolvedValue(missaoComPratico({ desafio_pratico_kit_apresentado: KIT_DECLARADO }));
    const usuario = await abrirDesafioComKits(missaoComPratico());

    const kit = await screen.findByLabelText(/kit apresentado/i);
    await waitFor(() =>
      expect(
        Array.from(kit.querySelectorAll("option")).map((opcao) => opcao.textContent),
      ).toEqual(["Nenhum kit", "Kit de robótica (1) — marco de Primeira missão"]),
    );
    expect(screen.getByText(/abre a customização dele/i)).toBeInTheDocument();

    await usuario.selectOptions(kit, "recompensa-kit");
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    await waitFor(() => expect(declararEspiado).toHaveBeenCalled());
    expect(declararEspiado.mock.calls[0][1].kit_apresentado_id).toBe("recompensa-kit");
  });

  it("o kit é opcional: sem escolha, vai nulo", async () => {
    const declararEspiado = vi
      .spyOn(trilhasApi, "declararDesafioDeDesbloqueio")
      .mockResolvedValue(missaoComPratico());
    const usuario = await abrirDesafioComKits(missaoComPratico());

    await screen.findByLabelText(/kit apresentado/i);
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    await waitFor(() => expect(declararEspiado).toHaveBeenCalled());
    expect(declararEspiado.mock.calls[0][1].kit_apresentado_id).toBeNull();
  });

  it("trilha sem recompensa aponta o bloco da recompensa", async () => {
    await abrirDesafioComKits(missaoComPratico(), []);

    expect(await screen.findByText(/não tem recompensa para escolher/i)).toBeInTheDocument();
    expect(screen.getByText(/bloco recompensa pelo desbloqueio/i)).toBeInTheDocument();
  });

  it("o quiz não mostra nem manda o kit", async () => {
    const declararEspiado = vi
      .spyOn(trilhasApi, "declararDesafioDeDesbloqueio")
      .mockResolvedValue(missao({ tipo_do_desafio_de_desbloqueio: "quiz" }));
    const usuario = await abrirDesafioComKits(
      missaoComPratico({ desafio_pratico_kit_apresentado: KIT_DECLARADO }),
    );

    await screen.findByLabelText(/kit apresentado/i);
    await usuario.click(screen.getByRole("radio", { name: /^quiz$/i }));
    expect(screen.queryByLabelText(/kit apresentado/i)).not.toBeInTheDocument();

    await usuario.type(screen.getByLabelText(/^enunciado da pergunta 1$/i), "1 + 1?");
    for (const posicao of [1, 2, 3, 4]) {
      await usuario.type(
        screen.getByLabelText(new RegExp(`^alternativa ${posicao} da pergunta 1$`, "i")),
        String(posicao),
      );
    }
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    await waitFor(() => expect(declararEspiado).toHaveBeenCalled());
    expect(declararEspiado.mock.calls[0][1]).not.toHaveProperty("kit_apresentado_id");
  });

  it("a sondagem não mostra a escolha do kit", async () => {
    await abrirDesafioComKits(missao({ e_sondagem: true }));

    await screen.findByText(/essa sondagem abre a trilha/i);
    expect(screen.queryByLabelText(/kit apresentado/i)).not.toBeInTheDocument();
  });

  it("reabre o kit declarado e o reenvia ao corrigir o critério", async () => {
    const declararEspiado = vi
      .spyOn(trilhasApi, "declararDesafioDeDesbloqueio")
      .mockResolvedValue(missaoComPratico({ desafio_pratico_kit_apresentado: KIT_DECLARADO }));
    const usuario = await abrirDesafioComKits(
      missaoComPratico({ desafio_pratico_kit_apresentado: KIT_DECLARADO }),
    );

    expect(await screen.findByLabelText(/kit apresentado/i)).toHaveValue("recompensa-kit");
    await usuario.type(screen.getByLabelText(/critério de aceite/i), " Só o robô.");
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    await waitFor(() => expect(declararEspiado).toHaveBeenCalled());
    expect(declararEspiado.mock.calls[0][1].kit_apresentado_id).toBe("recompensa-kit");
  });

  it("o kit declarado fora da lista segue escolhido, pelo nome da leitura", async () => {
    await abrirDesafioComKits(
      missaoComPratico({
        desafio_pratico_kit_apresentado: {
          recompensa_de_marco_id: "recompensa-fora",
          tipo_de_recurso_nome: "Kit de costura",
        },
      }),
      [],
    );

    const kit = await screen.findByLabelText(/kit apresentado/i);
    expect(kit).toHaveValue("recompensa-fora");
    expect(within(kit).getByRole("option", { name: "Kit de costura" })).toBeInTheDocument();
  });

  it("a recusa do kit chega com o motivo, sem limpar os outros campos", async () => {
    vi.spyOn(trilhasApi, "declararDesafioDeDesbloqueio").mockRejectedValue(
      new ErroDaApi(422, {
        codigo: "erro_de_validacao",
        mensagem: "O kit apresentado precisa ser uma recompensa de marco desta trilha.",
        campo: "kit_apresentado_id",
      }),
    );
    const usuario = await abrirDesafioComKits(missaoComPratico());

    await usuario.selectOptions(
      await screen.findByLabelText(/kit apresentado/i),
      "recompensa-kit",
    );
    await usuario.click(screen.getByRole("button", { name: /declarar desafio/i }));

    expect(
      await screen.findByText(/precisa ser uma recompensa de marco desta trilha/i),
    ).toBeInTheDocument();
    expect(screen.getByLabelText(/critério de aceite/i)).toHaveValue(CRITERIO_DE_ACEITE);
    expect(screen.getByLabelText(/título curto/i)).toHaveValue("Robô de sucata");
  });

  it("o resumo recolhido diz o kit declarado", async () => {
    await abrirDesafioComKits(
      missaoComPratico({ desafio_pratico_kit_apresentado: KIT_DECLARADO }),
    );

    expect(await screen.findByText(/apresentando o kit kit de robótica/i)).toBeInTheDocument();
  });
});

// ---------------------------------------------------------------------------
// O que o autor declarou para o desbloqueio, na pré-visualização (`RF-09-25`,
// `RF-09-84`, `RF-09-131`, `RF-09-141`, `RN-05-45`, `RN-05-46`).
// ---------------------------------------------------------------------------

async function abrirPreVisualizacao(
  missaoDaVez: MissaoDaTrilha,
  recompensas: recompensasApi.RecompensaDeMarco[] = [],
) {
  configurarSessao();
  vi.spyOn(trilhasApi, "listarMinhasTrilhas").mockResolvedValue([
    trilha({ missoes: [missaoDaVez] }),
  ]);
  vi.spyOn(poderesApi, "listarPoderes").mockResolvedValue({ itens: [], proximo_cursor: null });
  vi.spyOn(recursosApi, "listarTiposDeRecurso").mockResolvedValue([KIT_DE_ROBOTICA]);
  vi.spyOn(recompensasApi, "listarRecompensasDeMarco").mockResolvedValue(recompensas);

  render(<TelaDeAutoria />);
  const usuario = await abrirMissao();
  await usuario.click(await screen.findByRole("button", { name: /pré-visualizar missão/i }));
  return screen.findByRole("region", { name: /o que só você vê/i });
}

describe("pré-visualização: o que só o autor vê do desbloqueio (RF-09-25)", () => {
  it("a recompensa aparece pelo nome do recurso, sem quantidade e sem repetir (RF-09-84)", async () => {
    const trecho = await abrirPreVisualizacao(missaoComPratico(), [
      { ...RECOMPENSA_DO_KIT, quantidade: "3" },
      { ...RECOMPENSA_DO_KIT, id: "recompensa-kit-2", quantidade: "2" },
    ]);

    const lista = await within(trecho).findByRole("list", {
      name: /recompensa pelo desbloqueio/i,
    });
    const itens = within(lista).getAllByRole("listitem");
    expect(itens).toHaveLength(1);
    expect(itens[0]).toHaveTextContent(/^Kit de robótica$/);
    expect(trecho).not.toHaveTextContent(/\b3\b/);
  });

  it("sem recompensa, diz que nenhuma foi declarada (RF-09-84)", async () => {
    const trecho = await abrirPreVisualizacao(missao());

    expect(
      within(trecho).getByText(/nenhuma recompensa pelo desbloqueio declarada ainda/i),
    ).toBeInTheDocument();
  });

  it("o prático traz o título curto e o kit apresentado (RF-09-131, RF-09-141)", async () => {
    const trecho = await abrirPreVisualizacao(
      missaoComPratico({ desafio_pratico_kit_apresentado: KIT_DECLARADO }),
      [RECOMPENSA_DO_KIT],
    );

    expect(within(trecho).getByText("Título na vitrine: Robô de sucata")).toBeInTheDocument();
    expect(within(trecho).getByText("Kit apresentado: Kit de robótica")).toBeInTheDocument();
  });

  it("prático antigo, sem título nem kit, não mostra nenhum dos dois (RN-09-50)", async () => {
    const trecho = await abrirPreVisualizacao(
      missaoComPratico({
        desafio_pratico_titulo_curto: null,
        desafio_pratico_kit_apresentado: null,
      }),
    );

    expect(within(trecho).queryByText(/título na vitrine/i)).not.toBeInTheDocument();
    expect(within(trecho).queryByText(/kit apresentado/i)).not.toBeInTheDocument();
    expect(
      screen.getByRole("region", { name: /pré-visualização de primeira missão/i }),
    ).toHaveTextContent("Monte o robô e mostre ao Mestre.");
  });

  it("o quiz traz o corte de 60% (RN-05-45)", async () => {
    const trecho = await abrirPreVisualizacao(
      missao({ tipo_do_desafio_de_desbloqueio: "quiz", perguntas_do_desbloqueio: [] }),
    );

    expect(
      within(trecho).getByText("Passa quem acerta ao menos 60% das perguntas."),
    ).toBeInTheDocument();
  });

  it("a sondagem não tem corte: abre ao ser respondida (RN-05-46)", async () => {
    const trecho = await abrirPreVisualizacao(
      missao({
        e_sondagem: true,
        tipo_do_desafio_de_desbloqueio: "quiz",
        perguntas_do_desbloqueio: [],
      }),
    );

    expect(
      within(trecho).getByText(/a trilha abre assim que o guerreiro\(a\) responde/i),
    ).toBeInTheDocument();
    expect(within(trecho).queryByText(/60%/)).not.toBeInTheDocument();
  });
});
