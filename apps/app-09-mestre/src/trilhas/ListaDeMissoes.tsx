import { ErroDaApi, ehRecusaDeSessao } from "comum/api";
import { useSessao } from "comum/autenticacao";
import { Aviso, BlocoRecolhivel, Botao, EstadoDaLista, MarcaDeGravacao } from "comum/react";
import { useCallback, useEffect, useState } from "react";
import { lerIdentidade } from "../perfil/api";
import type { RecompensaDeMarco } from "../recompensas/api";
import type { TipoDeRecurso } from "../recursos/api";
import {
  type CadenciaDeColeta,
  type CorrecaoDaMissao,
  type DirecaoDoMovimento,
  type EtapaDoCiclo,
  type ExclusaoDaMissao,
  excluirMissao,
  type MissaoDaTrilha,
  moverMissao,
  type NivelDoLocal,
  type TipoDeColeta,
} from "./api";
import { Bibliografia } from "./Bibliografia";
import { BlocoDeAtividades } from "./BlocoDeAtividades";
import { BlocoDeConteudo } from "./BlocoDeConteudo";
import { CadenciaDeRetomada } from "./CadenciaDeRetomada";
import { DeclaracaoDeRecompensa } from "./DeclaracaoDeRecompensa";
import { DesafioDeDesbloqueio } from "./DesafioDeDesbloqueio";
import { EtiquetasOds } from "./EtiquetasOds";
import { FormularioDeDesafioDeColeta, ROTULO_DO_NIVEL } from "./FormularioDeDesafioDeColeta";
import { FormularioDeMissao } from "./FormularioDeMissao";
import { PreVisualizacaoDaMissao } from "./PreVisualizacaoDaMissao";
import { SeriesDoDesafio } from "./SeriesDoDesafio";

interface Props {
  idDaTrilha: string;
  missoes: MissaoDaTrilha[];
  tiposDeColeta: TipoDeColeta[];
  tiposDeRecurso: TipoDeRecurso[];
  recompensasDeMarco: RecompensaDeMarco[];
  onAtualizarMissao: (missao: MissaoDaTrilha) => void;
  onDeclararRecompensa: (recompensa: RecompensaDeMarco) => void;
  trilhaPublicada?: boolean;
  onCorrigirMissao?: (correcao: CorrecaoDaMissao) => void;
  onMoverMissoes?: (missoes: MissaoDaTrilha[]) => void;
  // A trava que a exclusão tira da trilha publicada, ou `null`: quem sabe é a
  // tela da trilha, que tem todas as etapas (`RF-09-139`).
  travaQueAExclusaoTira?: (missao: MissaoDaTrilha) => string | null;
  onExcluirMissao?: (idDaExcluida: string, exclusao: ExclusaoDaMissao) => void;
}

const ROTULO_DA_ETAPA: Record<EtapaDoCiclo, string> = {
  abertura: "Abertura",
  desenvolvimento: "Desenvolvimento",
  marcos: "Marcos",
  fechamento: "Fechamento",
};

const ROTULO_DA_CADENCIA_DE_COLETA: Record<CadenciaDeColeta, string> = {
  diaria: "Diária",
  semanal: "Semanal",
  mensal: "Mensal",
};

function rotuloDoNivel(nivel: NivelDoLocal): string {
  return ROTULO_DO_NIVEL[nivel] ?? nivel;
}

function resumoDaCadencia(missao: MissaoDaTrilha): string {
  return missao.cadencia_de_retomada && missao.cadencia_de_retomada.length > 0
    ? `Retomada em ${missao.cadencia_de_retomada.join(", ")} dias`
    : "Sem retomada declarada";
}

// A sondagem se chama pelo nome: para o Mestre ela não é o desbloqueio de
// uma missão, é o que abre a trilha e mostra de onde a turma parte
// (`RF-09-81`, `RN-09-30`).
function resumoDoDesafioDeDesbloqueio(missao: MissaoDaTrilha): string {
  if (missao.tipo_do_desafio_de_desbloqueio == null) {
    return missao.e_sondagem
      ? "Sondagem ainda sem perguntas."
      : "Ainda sem desafio de desbloqueio.";
  }
  // O quiz diz quantas perguntas tem, para o Mestre saber o tamanho do que
  // escreveu sem abrir o bloco (`RF-09-118`).
  if (missao.tipo_do_desafio_de_desbloqueio === "quiz") {
    const total = (missao.perguntas_do_desbloqueio ?? []).length;
    return missao.e_sondagem
      ? `Sondagem com ${total} pergunta(s).`
      : `Quiz com ${total} pergunta(s).`;
  }
  const kit = missao.desafio_pratico_kit_apresentado;
  return kit
    ? `Desafio prático declarado, apresentando o kit ${kit.tipo_de_recurso_nome}.`
    : "Desafio prático declarado.";
}

function resumoDosDesafiosDeColeta(missao: MissaoDaTrilha): string {
  const total = (missao.desafios_de_coleta ?? []).length;
  return total > 0
    ? `${total} desafio(s) de coleta declarado(s)`
    : "Nenhum desafio de coleta declarado.";
}

function resumoDasEtiquetasDaMissao(missao: MissaoDaTrilha): string {
  return missao.etiquetas_ods.length > 0
    ? `${missao.etiquetas_ods.length} objetivo(s) etiquetado(s)`
    : "Sem ODS etiquetado nesta missão.";
}

function resumoDasAtividades(missao: MissaoDaTrilha): string {
  return missao.atividades.length > 0
    ? `${missao.atividades.length} atividade(s)`
    : "Nenhuma atividade declarada.";
}

function resumoDosConteudos(missao: MissaoDaTrilha): string {
  const total = (missao.conteudos ?? []).length;
  return total > 0 ? `${total} conteúdo(s)` : "Nenhum conteúdo declarado.";
}

function resumoDaBibliografia(missao: MissaoDaTrilha): string {
  const total = (missao.bibliografia ?? []).length;
  return total > 0 ? `${total} entrada(s) de bibliografia` : "Nenhuma bibliografia declarada.";
}

function resumoDaRecompensa(quantidade: number): string {
  return quantidade > 0
    ? `${quantidade} recompensa(s) declarada(s)`
    : "Nenhuma recompensa declarada para este marco.";
}

// A linha recolhida da missão: a etapa fica de fora, porque é a página
// aberta (`RF-09-142`, design — decisão 1).
function resumoDaMissao(missao: MissaoDaTrilha): string {
  return [
    missao.e_sondagem ? "Sondagem" : null,
    missao.obrigatoria ? "Obrigatória" : "Opcional",
    `Dificuldade ${missao.nivel_de_dificuldade}`,
  ]
    .filter(Boolean)
    .join(" · ");
}

// A trilha em rascunho existe sem sondagem — a marcação só distingue quando
// o Mestre a declara (`RF-09-81`, design — decisões).
export function ListaDeMissoes({
  idDaTrilha,
  missoes,
  tiposDeColeta,
  tiposDeRecurso,
  recompensasDeMarco,
  onAtualizarMissao,
  onDeclararRecompensa,
  trilhaPublicada = false,
  onCorrigirMissao,
  onMoverMissoes,
  travaQueAExclusaoTira,
  onExcluirMissao,
}: Props) {
  const [confirmandoExclusao, definirConfirmandoExclusao] = useState<string | null>(null);
  const [excluindo, definirExcluindo] = useState(false);
  const [missaoEmCorrecao, definirMissaoEmCorrecao] = useState<string | null>(null);
  const [recusaDoMovimento, definirRecusaDoMovimento] = useState<Record<string, string>>({});
  const [movendo, definirMovendo] = useState(false);
  const [missaoComFormularioDeColeta, definirMissaoComFormularioDeColeta] = useState<
    string | null
  >(null);
  const [missaoEmPreVisualizacao, definirMissaoEmPreVisualizacao] = useState<string | null>(
    null,
  );
  // Os blocos que fecham ao gravar (atividade, desafio de coleta) desmontam
  // o formulário — o bloco recolhível, que permanece, guarda o instante da
  // última gravação de cada um (documento 15 §6.2, design — decisão 5). O
  // bloco Conteúdo guarda o próprio, porque agora tem vários atos.
  const [gravadoEm, definirGravadoEm] = useState<Record<string, Date>>({});
  // O crédito da pré-visualização é o **nick** do Mestre em sessão, decisão
  // do fundador de 2026-09-16 — o Guerreiro(a) lê o nome da persona, então
  // os dois textos diferem de propósito (design — decisão 5).
  const [nickDoMestre, definirNickDoMestre] = useState<string | null>(null);
  const { sessao, tratarRecusaDeSessao } = useSessao();
  const tipoPorId = new Map(tiposDeColeta.map((tipo) => [tipo.id, tipo]));

  const carregarNick = useCallback(async () => {
    if (!sessao) return;
    try {
      definirNickDoMestre((await lerIdentidade(sessao.token)).nick);
    } catch {
      // O crédito é acessório: falhar aqui deixa a pré-visualização no texto
      // de reserva, e não impede o Mestre de pré-visualizar.
    }
  }, [sessao]);

  useEffect(() => {
    carregarNick();
  }, [carregarNick]);

  // Sobe ou desce trocando de lugar com a vizinha da sequência da trilha; a
  // recusa do núcleo — o extremo, a sondagem — aparece sob a linha, com o
  // motivo dele (`RF-09-137`, `RN-09-57`).
  async function mover(missao: MissaoDaTrilha, direcao: DirecaoDoMovimento) {
    if (!sessao) return;
    definirMovendo(true);
    definirRecusaDoMovimento((atual) => {
      const { [missao.id]: _removida, ...resto } = atual;
      return resto;
    });
    try {
      const { missoes: trocadas } = await moverMissao(missao.id, direcao, sessao.token);
      onMoverMissoes?.(trocadas);
    } catch (erro) {
      if (ehRecusaDeSessao(erro)) {
        tratarRecusaDeSessao();
        return;
      }
      definirRecusaDoMovimento((atual) => ({
        ...atual,
        [missao.id]:
          erro instanceof ErroDaApi
            ? erro.message
            : "Não foi possível mover a missão. Tente novamente em instantes.",
      }));
    } finally {
      definirMovendo(false);
    }
  }

  // Confirmada, a missão é carimbada no núcleo e sai da lista; a recusa —
  // partida de quiz aberta numa atividade dela — aparece sob a linha, com o
  // motivo dele (`RF-09-138`, `RN-09-47`).
  async function excluir(missao: MissaoDaTrilha) {
    if (!sessao) return;
    definirExcluindo(true);
    try {
      const exclusao = await excluirMissao(missao.id, sessao.token);
      definirConfirmandoExclusao(null);
      onExcluirMissao?.(missao.id, exclusao);
    } catch (erro) {
      if (ehRecusaDeSessao(erro)) {
        tratarRecusaDeSessao();
        return;
      }
      definirConfirmandoExclusao(null);
      definirRecusaDoMovimento((atual) => ({
        ...atual,
        [missao.id]:
          erro instanceof ErroDaApi
            ? erro.message
            : "Não foi possível excluir a missão. Tente novamente em instantes.",
      }));
    } finally {
      definirExcluindo(false);
    }
  }

  function fraseDaConfirmacao(missao: MissaoDaTrilha): string {
    const base =
      "A missão e o que pertence a ela saem da trilha. O que os Guerreiros(as) já fizeram " +
      "nela fica guardado.";
    const trava = travaQueAExclusaoTira?.(missao) ?? null;
    return trava ? `${base} A trilha sai do ar: fica faltando ${trava}.` : base;
  }

  if (missoes.length === 0) {
    return <EstadoDaLista>Nenhuma missão acrescentada ainda.</EstadoDaLista>;
  }

  const missoesNaOrdem = [...missoes].sort((a, b) => a.posicao - b.posicao);

  function marcarGravado(chave: string) {
    definirGravadoEm((atual) => ({ ...atual, [chave]: new Date() }));
  }

  // Com mais de uma missão na etapa, cada missão inteira vira bloco
  // recolhível que nasce fechado; sozinha, ela segue aberta, sem o bloco
  // (`RF-09-142`, documento 15 §6.1, design — decisões 1 a 3).
  const recolherMissoes = missoesNaOrdem.length > 1;

  function corpoDaMissao(missao: MissaoDaTrilha) {
    return (
      <>
        <div className="lista-de-missoes__linha">
          <span className="lista-de-missoes__posicao">{missao.posicao}.</span>
          <span className="lista-de-missoes__titulo">{missao.titulo}</span>
          {missao.e_sondagem && <span className="lista-de-missoes__sondagem">Sondagem</span>}
          <span className="lista-de-missoes__etapa">
            {ROTULO_DA_ETAPA[missao.etapa_do_ciclo] ?? missao.etapa_do_ciclo}
          </span>
          <span className="lista-de-missoes__obrigatoriedade">
            {missao.obrigatoria ? "Obrigatória" : "Opcional"}
          </span>
          <span className="lista-de-missoes__dificuldade">
            Dificuldade {missao.nivel_de_dificuldade}
          </span>
        </div>
        {missao.materiais && missao.materiais.length > 0 && (
          <p className="lista-de-missoes__materiais">
            Materiais para a aula: {missao.materiais.join(", ")}
          </p>
        )}

        <div className="lista-de-missoes__atos">
          <Botao
            variante="secundaria"
            onClick={() =>
              definirMissaoEmCorrecao(missaoEmCorrecao === missao.id ? null : missao.id)
            }
          >
            Corrigir missão
          </Botao>
          <Botao
            variante="secundaria"
            desabilitado={movendo}
            onClick={() => mover(missao, "cima")}
          >
            Subir
          </Botao>
          <Botao
            variante="secundaria"
            desabilitado={movendo}
            onClick={() => mover(missao, "baixo")}
          >
            Descer
          </Botao>
          {confirmandoExclusao !== missao.id && (
            <Botao
              variante="secundaria"
              desabilitado={excluindo}
              onClick={() => {
                definirRecusaDoMovimento((atual) => {
                  const { [missao.id]: _removida, ...resto } = atual;
                  return resto;
                });
                definirConfirmandoExclusao(missao.id);
              }}
            >
              Excluir missão
            </Botao>
          )}
        </div>
        {confirmandoExclusao === missao.id && (
          <div className="lista-de-missoes__confirmacao">
            <p role="alert">{fraseDaConfirmacao(missao)}</p>
            <Botao
              variante="secundaria"
              desabilitado={excluindo}
              onClick={() => excluir(missao)}
            >
              Confirmar exclusão
            </Botao>
            <Botao variante="secundaria" onClick={() => definirConfirmandoExclusao(null)}>
              Manter missão
            </Botao>
          </div>
        )}
        {recusaDoMovimento[missao.id] && (
          <Aviso tipo="erro">{recusaDoMovimento[missao.id]}</Aviso>
        )}

        {missaoEmCorrecao === missao.id && (
          <FormularioDeMissao
            idDaTrilha={idDaTrilha}
            proximaPosicao={missao.posicao}
            etapaInicial={missao.etapa_do_ciclo}
            missao={missao}
            trilhaPublicada={trilhaPublicada}
            onSalvo={() => definirMissaoEmCorrecao(null)}
            onCorrigida={(correcao) => {
              definirMissaoEmCorrecao(null);
              marcarGravado(`${missao.id}:missao`);
              onCorrigirMissao?.(correcao);
            }}
            onCancelar={() => definirMissaoEmCorrecao(null)}
          />
        )}
        <MarcaDeGravacao instante={gravadoEm[`${missao.id}:missao`] ?? null} />

        <BlocoRecolhivel titulo="Conteúdo" resumo={resumoDosConteudos(missao)}>
          <BlocoDeConteudo missao={missao} onAtualizada={onAtualizarMissao} />
        </BlocoRecolhivel>

        <BlocoRecolhivel titulo="Bibliografia" resumo={resumoDaBibliografia(missao)}>
          <Bibliografia
            idDaMissao={missao.id}
            entradas={missao.bibliografia ?? []}
            onSalva={(bibliografia) =>
              onAtualizarMissao({
                ...missao,
                bibliografia: [...(missao.bibliografia ?? []), bibliografia],
              })
            }
          />
        </BlocoRecolhivel>

        <BlocoRecolhivel titulo="Cadência de retomada" resumo={resumoDaCadencia(missao)}>
          <CadenciaDeRetomada missao={missao} onAtualizada={onAtualizarMissao} />
        </BlocoRecolhivel>

        <BlocoRecolhivel titulo="Atividades" resumo={resumoDasAtividades(missao)}>
          <BlocoDeAtividades missao={missao} onAtualizada={onAtualizarMissao} />
        </BlocoRecolhivel>

        <BlocoRecolhivel
          titulo={missao.e_sondagem ? "Sondagem" : "Desafio de desbloqueio"}
          resumo={resumoDoDesafioDeDesbloqueio(missao)}
        >
          <DesafioDeDesbloqueio
            missao={missao}
            onAtualizada={onAtualizarMissao}
            missoes={missoes}
            tiposDeRecurso={tiposDeRecurso}
            recompensasDeMarco={recompensasDeMarco}
          />
        </BlocoRecolhivel>

        <BlocoRecolhivel
          titulo="Recompensa pelo desbloqueio"
          resumo={resumoDaRecompensa(
            recompensasDeMarco.filter((r) => r.missao_id === missao.id).length,
          )}
        >
          <DeclaracaoDeRecompensa
            idDaTrilha={idDaTrilha}
            missao={missao}
            tiposDeRecurso={tiposDeRecurso}
            recompensas={recompensasDeMarco.filter((r) => r.missao_id === missao.id)}
            onDeclarada={onDeclararRecompensa}
          />
        </BlocoRecolhivel>

        <BlocoRecolhivel
          titulo="Desafios de coleta"
          resumo={resumoDosDesafiosDeColeta(missao)}
        >
          <section aria-label={`Desafios de coleta de ${missao.titulo}`}>
            {(missao.desafios_de_coleta ?? []).length === 0 ? (
              <p>Esta missão ainda não tem desafio de coleta declarado.</p>
            ) : (
              <ul>
                {(missao.desafios_de_coleta ?? []).map((desafio) => {
                  const tipo = tipoPorId.get(desafio.tipo_de_coleta_id);
                  return (
                    <li key={desafio.id}>
                      {tipo ? tipo.nome : "Tipo de coleta"} ·{" "}
                      {ROTULO_DA_CADENCIA_DE_COLETA[desafio.cadencia]} ·{" "}
                      {rotuloDoNivel(desafio.granularidade_exigida)} ·{" "}
                      {desafio.registros_que_pontuam_por_periodo} registro(s) por período
                      <SeriesDoDesafio
                        idDaTrilha={idDaTrilha}
                        idDoDesafio={desafio.id}
                        unidade={tipo?.unidade ?? ""}
                      />
                    </li>
                  );
                })}
              </ul>
            )}

            {missaoComFormularioDeColeta === missao.id ? (
              <FormularioDeDesafioDeColeta
                idDaMissao={missao.id}
                tiposDeColeta={tiposDeColeta}
                onSalvo={(desafio) => {
                  definirMissaoComFormularioDeColeta(null);
                  marcarGravado(`${missao.id}:coleta`);
                  onAtualizarMissao({
                    ...missao,
                    desafios_de_coleta: [...(missao.desafios_de_coleta ?? []), desafio],
                  });
                }}
                onCancelar={() => definirMissaoComFormularioDeColeta(null)}
              />
            ) : (
              <Botao
                variante="secundaria"
                onClick={() => definirMissaoComFormularioDeColeta(missao.id)}
              >
                Novo desafio de coleta
              </Botao>
            )}
            <MarcaDeGravacao instante={gravadoEm[`${missao.id}:coleta`] ?? null} />
          </section>
        </BlocoRecolhivel>

        <BlocoRecolhivel titulo="ODS da missão" resumo={resumoDasEtiquetasDaMissao(missao)}>
          <EtiquetasOds
            alvo="missao"
            id={missao.id}
            etiquetas={missao.etiquetas_ods}
            onSalvo={(etiquetas) => onAtualizarMissao({ ...missao, etiquetas_ods: etiquetas })}
          />
        </BlocoRecolhivel>

        {missaoEmPreVisualizacao === missao.id ? (
          <PreVisualizacaoDaMissao
            missao={missao}
            autorNome={nickDoMestre}
            recompensas={recompensasDeMarco.filter((r) => r.missao_id === missao.id)}
            tiposDeRecurso={tiposDeRecurso}
            onFechar={() => definirMissaoEmPreVisualizacao(null)}
          />
        ) : (
          <Botao
            variante="secundaria"
            onClick={() => definirMissaoEmPreVisualizacao(missao.id)}
          >
            Pré-visualizar missão
          </Botao>
        )}
      </>
    );
  }

  return (
    <ul className="lista-de-missoes" aria-label="Missões da trilha">
      {missoesNaOrdem.map((missao) => (
        <li key={missao.id} className="lista-de-missoes__item">
          {recolherMissoes ? (
            <BlocoRecolhivel
              titulo={`${missao.posicao}. ${missao.titulo}`}
              resumo={resumoDaMissao(missao)}
            >
              {corpoDaMissao(missao)}
            </BlocoRecolhivel>
          ) : (
            corpoDaMissao(missao)
          )}
        </li>
      ))}
    </ul>
  );
}
