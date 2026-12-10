import { ErroDaApi, ehRecusaDeSessao } from "comum/api";
import { useSessao } from "comum/autenticacao";
import {
  Aviso,
  BlocoRecolhivel,
  Botao,
  Cabecalho,
  MarcaDeGravacao,
  Moldura,
} from "comum/react";
import { useCallback, useEffect, useState } from "react";
import { listarRecompensasDeMarco, type RecompensaDeMarco } from "../recompensas/api";
import type { TipoDeRecurso } from "../recursos/api";
import {
  type CorrecaoDaMissao,
  type EtapaDoCiclo,
  type ExclusaoDaMissao,
  type MissaoDaTrilha,
  publicarTrilha,
  type TipoDeColeta,
  type TrilhaDoMestre,
} from "./api";
import { EtiquetasOds } from "./EtiquetasOds";
import { FormularioDeCulminancia } from "./FormularioDeCulminancia";
import { FormularioDeMissao } from "./FormularioDeMissao";
import { ListaDeMissoes } from "./ListaDeMissoes";

interface Props {
  trilha: TrilhaDoMestre;
  tiposDeColeta: TipoDeColeta[];
  tiposDeRecurso: TipoDeRecurso[];
  aoVoltar: () => void;
  onAtualizarTrilha: (trilha: TrilhaDoMestre) => void;
}

const ROTULO_DA_MODALIDADE_DA_CULMINANCIA: Record<string, string> = {
  individual: "Individual",
  em_equipe: "Em equipe",
};

// A trilha em rascunho ou despublicada é a única que se publica — trilha já
// publicada não oferece a ação de novo (`RF-09-05`, `RF-09-11`).
const SITUACOES_QUE_PODEM_PUBLICAR = new Set(["rascunho", "despublicada"]);

// As quatro etapas do ciclo, fixas e sempre apresentadas, mesmo vazias
// (`RF-09-03`, design — decisão 3).
const ETAPAS_DO_CICLO: EtapaDoCiclo[] = [
  "abertura",
  "desenvolvimento",
  "marcos",
  "fechamento",
];

const ROTULO_DA_ETAPA: Record<EtapaDoCiclo, string> = {
  abertura: "Abertura",
  desenvolvimento: "Desenvolvimento",
  marcos: "Marcos",
  fechamento: "Fechamento",
};

function missoesPorEtapa(trilha: TrilhaDoMestre): Record<EtapaDoCiclo, MissaoDaTrilha[]> {
  const grupos: Record<EtapaDoCiclo, MissaoDaTrilha[]> = {
    abertura: [],
    desenvolvimento: [],
    marcos: [],
    fechamento: [],
  };
  for (const missao of trilha.missoes) {
    grupos[missao.etapa_do_ciclo].push(missao);
  }
  return grupos;
}

function juntarEmPortugues(itens: string[]): string {
  if (itens.length <= 1) return itens.join("");
  return `${itens.slice(0, -1).join(", ")} e ${itens[itens.length - 1]}`;
}

// As mesmas três travas que o núcleo recusa, derivadas do payload que a
// tela já tem — refeitas a cada declaração do Mestre, sem refetch, como
// `coberturaDaTrilha` já faz. O painel é checklist: quem recusa a
// publicação continua sendo o núcleo (`RF-09-06`, `RF-09-07`, `RF-09-82`,
// design — decisões 1 e 2).
function travasPendentesDaTrilha(trilha: TrilhaDoMestre): string[] {
  const travas: string[] = [];
  if (!trilha.missoes.some((missao) => missao.e_sondagem)) {
    travas.push("a missão de sondagem");
  }
  if (!trilha.missoes.some((missao) => (missao.desafios_de_coleta ?? []).length > 0)) {
    travas.push("o desafio de coleta de dados reais");
  }
  if (!trilha.culminancia) {
    travas.push("a culminância");
  }
  return travas;
}

// A cobertura é a união dos objetivos da trilha e das missões dela, sempre
// agregada por trilha e nunca por Guerreiro(a) — refeita a cada confirmação
// para a tela acompanhar o que o Mestre acabou de declarar (`RF-09-94`,
// `RN-01-24`).
function coberturaDaTrilha(trilha: TrilhaDoMestre): number[] {
  const objetivos = new Set<number>();
  for (const etiqueta of trilha.etiquetas_ods) objetivos.add(etiqueta.objetivo);
  for (const missao of trilha.missoes) {
    for (const etiqueta of missao.etiquetas_ods) objetivos.add(etiqueta.objetivo);
  }
  return [...objetivos].sort((a, b) => a - b);
}

function comCoberturaRefeita(trilha: TrilhaDoMestre): TrilhaDoMestre {
  return {
    ...trilha,
    cobertura_ods: { ...trilha.cobertura_ods, objetivos: coberturaDaTrilha(trilha) },
  };
}

function resumoDasEtiquetasDaTrilha(trilha: TrilhaDoMestre): string {
  return trilha.etiquetas_ods.length > 0
    ? `${trilha.etiquetas_ods.length} objetivo(s) etiquetado(s)`
    : "Nenhum ODS etiquetado nesta trilha.";
}

function resumoDaCobertura(trilha: TrilhaDoMestre): string {
  return trilha.cobertura_ods.objetivos.length > 0
    ? `${trilha.cobertura_ods.objetivos.map((objetivo) => `ODS ${objetivo}`).join(", ")} · ${trilha.cobertura_ods.ciclo}`
    : "Nenhum ODS coberto por esta trilha ainda.";
}

// A culminância vem de `GET /trilhas/minhas`, gravada em qualquer sessão —
// nunca só a declarada nesta. O resumo repete a modalidade para o Mestre
// saber o que está valendo sem abrir o bloco (`RF-09-29`, `RF-09-30`).
function resumoDaCulminancia(trilha: TrilhaDoMestre): string {
  if (!trilha.culminancia) return "Esta trilha ainda não tem a culminância declarada.";
  const modalidade =
    ROTULO_DA_MODALIDADE_DA_CULMINANCIA[trilha.culminancia.modalidade] ??
    trilha.culminancia.modalidade;
  return `Culminância declarada · ${modalidade}`;
}

export function TelaDaTrilha({
  trilha,
  tiposDeColeta,
  tiposDeRecurso,
  aoVoltar,
  onAtualizarTrilha,
}: Props) {
  const { sessao, tratarRecusaDeSessao } = useSessao();
  const [mostrarFormulario, definirMostrarFormulario] = useState(false);
  const [mostrarFormularioDeCulminancia, definirMostrarFormularioDeCulminancia] =
    useState(false);
  const [recusaDaPublicacao, definirRecusaDaPublicacao] = useState<string | null>(null);
  const [publicando, definirPublicando] = useState(false);
  const [recompensasDeMarco, definirRecompensasDeMarco] = useState<RecompensaDeMarco[]>([]);
  const [culminanciaGravadaEm, definirCulminanciaGravadaEm] = useState<Date | null>(null);
  const [missaoGravadaEm, definirMissaoGravadaEm] = useState<Date | null>(null);
  const [etapaAberta, definirEtapaAberta] = useState<EtapaDoCiclo>("abertura");

  const carregarRecompensas = useCallback(async () => {
    if (!sessao) return;
    try {
      definirRecompensasDeMarco(await listarRecompensasDeMarco(trilha.id, sessao.token));
    } catch {
      // A leitura das recompensas já declaradas é auxiliar: falhar aqui não
      // impede o Mestre de continuar declarando ou editando a trilha.
    }
  }, [sessao, trilha.id]);

  useEffect(() => {
    carregarRecompensas();
  }, [carregarRecompensas]);

  function aoAcrescentarMissao(missao: MissaoDaTrilha) {
    definirMostrarFormulario(false);
    definirMissaoGravadaEm(new Date());
    onAtualizarTrilha(
      comCoberturaRefeita({ ...trilha, missoes: [...trilha.missoes, missao] }),
    );
  }

  function aoAtualizarMissao(missaoAtualizada: MissaoDaTrilha) {
    onAtualizarTrilha(
      comCoberturaRefeita({
        ...trilha,
        missoes: trilha.missoes.map((missao) =>
          missao.id === missaoAtualizada.id ? missaoAtualizada : missao,
        ),
      }),
    );
  }

  // A correção e o movimento devolvem a missão sem os blocos aninhados, como
  // a criação: só os campos da própria missão se sobrepõem ao que a tela já
  // tem (design — decisão 7).
  function comCamposDaMissao(atual: MissaoDaTrilha, nova: MissaoDaTrilha): MissaoDaTrilha {
    return {
      ...atual,
      titulo: nova.titulo,
      posicao: nova.posicao,
      nivel_de_dificuldade: nova.nivel_de_dificuldade,
      obrigatoria: nova.obrigatoria,
      e_sondagem: nova.e_sondagem,
      etapa_do_ciclo: nova.etapa_do_ciclo,
    };
  }

  function comMissoesSobrepostas(novas: MissaoDaTrilha[]): MissaoDaTrilha[] {
    const porId = new Map(novas.map((missao) => [missao.id, missao]));
    return trilha.missoes.map((missao) => {
      const nova = porId.get(missao.id);
      return nova ? comCamposDaMissao(missao, nova) : missao;
    });
  }

  // A situação vem da resposta: a correção que desmarca a sondagem de
  // trilha publicada a tira do ar, com o motivo gerado (`RN-09-59`).
  function aoCorrigirMissao(correcao: CorrecaoDaMissao) {
    onAtualizarTrilha({
      ...trilha,
      situacao: correcao.situacao_da_trilha,
      motivo_da_situacao: correcao.motivo_da_situacao,
      missoes: comMissoesSobrepostas([correcao.missao]),
    });
  }

  function aoMoverMissoes(trocadas: MissaoDaTrilha[]) {
    onAtualizarTrilha({ ...trilha, missoes: comMissoesSobrepostas(trocadas) });
  }

  // A trava que a exclusão tira da trilha publicada: a sondagem, ou o único
  // desafio de coleta — decidido aqui, que vê todas as etapas (`RF-09-139`,
  // design — decisão 9). Quem despublica de fato é o núcleo.
  function travaQueAExclusaoTira(missao: MissaoDaTrilha): string | null {
    if (trilha.situacao !== "publicada") return null;
    if (missao.e_sondagem) return "a missão de sondagem";
    const temColeta = (outra: MissaoDaTrilha) => (outra.desafios_de_coleta ?? []).length > 0;
    if (
      temColeta(missao) &&
      !trilha.missoes.some((outra) => outra.id !== missao.id && temColeta(outra))
    ) {
      return "o desafio de coleta de dados reais";
    }
    return null;
  }

  // A excluída sai, as que subiram trazem a posição nova, e a situação vem da
  // resposta (`RF-09-138`, `RN-09-59`).
  function aoExcluirMissao(idDaExcluida: string, exclusao: ExclusaoDaMissao) {
    const restantes = comMissoesSobrepostas(exclusao.missoes).filter(
      (missao) => missao.id !== idDaExcluida,
    );
    onAtualizarTrilha(
      comCoberturaRefeita({
        ...trilha,
        situacao: exclusao.situacao_da_trilha,
        motivo_da_situacao: exclusao.motivo_da_situacao,
        missoes: restantes,
      }),
    );
  }

  async function aoPublicar() {
    if (!sessao) return;
    definirRecusaDaPublicacao(null);
    definirPublicando(true);
    try {
      const trilhaAtualizada = await publicarTrilha(trilha.id, sessao.token);
      onAtualizarTrilha({ ...trilha, ...trilhaAtualizada });
    } catch (erro) {
      if (ehRecusaDeSessao(erro)) {
        tratarRecusaDeSessao();
        return;
      }
      // O núcleo já devolve, em linguagem simples, todas as travas que
      // faltam de uma vez — a tela só repassa a mensagem (`RF-09-08`,
      // `RF-09-12`).
      if (erro instanceof ErroDaApi) {
        definirRecusaDaPublicacao(erro.message);
        return;
      }
      definirRecusaDaPublicacao(
        "Não foi possível publicar a trilha. Tente novamente em instantes.",
      );
    } finally {
      definirPublicando(false);
    }
  }

  const podePublicar = SITUACOES_QUE_PODEM_PUBLICAR.has(trilha.situacao);
  const grupos = missoesPorEtapa(trilha);
  const travasPendentes = travasPendentesDaTrilha(trilha);

  return (
    <Moldura>
      <Cabecalho
        titulo={trilha.nome}
        subtitulo={trilha.objetivo}
        acao={{ rotulo: "Voltar", aoAcionar: aoVoltar }}
      />

      {trilha.motivo_da_situacao && <Aviso tipo="atencao">{trilha.motivo_da_situacao}</Aviso>}

      <BlocoRecolhivel titulo="ODS da trilha" resumo={resumoDasEtiquetasDaTrilha(trilha)}>
        <EtiquetasOds
          alvo="trilha"
          id={trilha.id}
          etiquetas={trilha.etiquetas_ods}
          onSalvo={(etiquetas) =>
            onAtualizarTrilha(comCoberturaRefeita({ ...trilha, etiquetas_ods: etiquetas }))
          }
        />
      </BlocoRecolhivel>

      <BlocoRecolhivel titulo="Cobertura de ODS da trilha" resumo={resumoDaCobertura(trilha)}>
        <section aria-label="Cobertura de ODS da trilha">
          {trilha.cobertura_ods.objetivos.length > 0 ? (
            <p>{resumoDaCobertura(trilha)}</p>
          ) : (
            <p>Ainda não há ODS coberto, nem pela trilha nem pelas missões dela.</p>
          )}
        </section>
      </BlocoRecolhivel>

      <BlocoRecolhivel titulo="Culminância" resumo={resumoDaCulminancia(trilha)}>
        {trilha.culminancia && !mostrarFormularioDeCulminancia && (
          <>
            <p>
              {trilha.culminancia.descricao} ·{" "}
              {ROTULO_DA_MODALIDADE_DA_CULMINANCIA[trilha.culminancia.modalidade] ??
                trilha.culminancia.modalidade}
            </p>
            <p>Critério de validação: {trilha.culminancia.criterio_de_validacao}</p>
          </>
        )}
        {!trilha.culminancia && !mostrarFormularioDeCulminancia && (
          <p>Esta trilha ainda não tem a culminância declarada.</p>
        )}

        {mostrarFormularioDeCulminancia ? (
          <FormularioDeCulminancia
            idDaTrilha={trilha.id}
            culminancia={trilha.culminancia ?? null}
            onSalvo={(culminancia) => {
              definirMostrarFormularioDeCulminancia(false);
              definirCulminanciaGravadaEm(new Date());
              onAtualizarTrilha({ ...trilha, culminancia });
            }}
            onCancelar={() => definirMostrarFormularioDeCulminancia(false)}
          />
        ) : (
          <Botao
            variante="secundaria"
            onClick={() => definirMostrarFormularioDeCulminancia(true)}
          >
            {trilha.culminancia ? "Alterar culminância" : "Declarar culminância"}
          </Botao>
        )}
        <MarcaDeGravacao instante={culminanciaGravadaEm} />
      </BlocoRecolhivel>

      {podePublicar && (
        <section aria-label="Pendências para publicar" className="tela-da-trilha__pendencias">
          {travasPendentes.length > 0 ? (
            <p>Ainda falta declarar: {juntarEmPortugues(travasPendentes)}.</p>
          ) : (
            <p>Não falta nada para publicar.</p>
          )}
        </section>
      )}

      {podePublicar && (
        <Botao onClick={aoPublicar} desabilitado={publicando}>
          Publicar trilha
        </Botao>
      )}
      {recusaDaPublicacao && <Aviso tipo="erro">{recusaDaPublicacao}</Aviso>}

      {!mostrarFormulario && (
        <Botao onClick={() => definirMostrarFormulario(true)}>Nova missão</Botao>
      )}

      {mostrarFormulario && (
        <FormularioDeMissao
          idDaTrilha={trilha.id}
          proximaPosicao={trilha.missoes.length + 1}
          etapaInicial={etapaAberta}
          onSalvo={aoAcrescentarMissao}
          onCancelar={() => definirMostrarFormulario(false)}
        />
      )}
      <MarcaDeGravacao instante={missaoGravadaEm} />

      <nav aria-label="Etapas do ciclo" className="tela-da-trilha__etapas">
        {ETAPAS_DO_CICLO.map((etapa) => (
          <button
            key={etapa}
            type="button"
            className="tela-da-trilha__etapa"
            aria-current={etapa === etapaAberta ? "true" : undefined}
            onClick={() => definirEtapaAberta(etapa)}
          >
            {ROTULO_DA_ETAPA[etapa]} ({grupos[etapa].length})
          </button>
        ))}
      </nav>

      <ListaDeMissoes
        idDaTrilha={trilha.id}
        missoes={grupos[etapaAberta]}
        tiposDeColeta={tiposDeColeta}
        tiposDeRecurso={tiposDeRecurso}
        recompensasDeMarco={recompensasDeMarco}
        onAtualizarMissao={aoAtualizarMissao}
        trilhaPublicada={trilha.situacao === "publicada"}
        onCorrigirMissao={aoCorrigirMissao}
        onMoverMissoes={aoMoverMissoes}
        travaQueAExclusaoTira={travaQueAExclusaoTira}
        onExcluirMissao={aoExcluirMissao}
        onDeclararRecompensa={(recompensa) =>
          definirRecompensasDeMarco((atuais) => [...atuais, recompensa])
        }
      />
    </Moldura>
  );
}
