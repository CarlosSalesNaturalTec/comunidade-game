import { ErroDaApi, ehRecusaDeSessao } from "comum/api";
import { useSessao } from "comum/autenticacao";
import { Aviso, Botao, Campo, MarcaDeGravacao, MidiaDoNucleo } from "comum/react";
import { useId, useState } from "react";
import type { RecompensaDeMarco } from "../recompensas/api";
import type { TipoDeRecurso } from "../recursos/api";
import {
  abrirEnvioDaImagemDaPergunta,
  acrescentarPerguntaDoDesbloqueio,
  confirmarEnvioDaImagemDaPergunta,
  corrigirPerguntaDoDesbloqueio,
  declararDesafioDeDesbloqueio,
  enviarArquivo,
  FORMATOS_DA_IMAGEM_DA_PERGUNTA,
  FORMATOS_DA_IMAGEM_DA_PERGUNTA_EM_PORTUGUES,
  type FormaDeComprovacao,
  lerImagemDaPergunta,
  type MissaoDaTrilha,
  type PerguntaDoDesbloqueio,
  type PerguntaDoDesbloqueioEntrada,
  ROTULO_DA_FORMA_DE_COMPROVACAO,
  removerPerguntaDoDesbloqueio,
  TAMANHO_TETO_DA_IMAGEM_DA_PERGUNTA,
  TETO_DO_TITULO_CURTO,
  type TipoDeDesafioDeDesbloqueio,
} from "./api";

interface Props {
  missao: MissaoDaTrilha;
  onAtualizada: (missao: MissaoDaTrilha) => void;
  // As recompensas de marco da trilha são as opções do kit apresentado; os
  // tipos de recurso e as missões dão nome a cada uma (`RF-09-141`).
  missoes?: MissaoDaTrilha[];
  tiposDeRecurso?: TipoDeRecurso[];
  recompensasDeMarco?: RecompensaDeMarco[];
}

interface OpcaoDeKit {
  id: string;
  rotulo: string;
}

// Cada recompensa da trilha vira opção pelo tipo de recurso e pela missão do
// marco. O kit já declarado que não está na lista — a leitura auxiliar das
// recompensas falhou — entra pelo nome que a leitura da missão trouxe: sem
// ele a escolha reabriria em "nenhum" e a próxima gravação apagaria o kit
// (`RF-09-141`, design — decisão 3).
function opcoesDeKit(
  missao: MissaoDaTrilha,
  missoes: MissaoDaTrilha[],
  tiposDeRecurso: TipoDeRecurso[],
  recompensas: RecompensaDeMarco[],
): OpcaoDeKit[] {
  const nomeDoTipo = new Map(tiposDeRecurso.map((tipo) => [tipo.id, tipo.nome]));
  const tituloDaMissao = new Map(missoes.map((item) => [item.id, item.titulo]));
  const opcoes = recompensas.map((recompensa) => {
    const tipo = nomeDoTipo.get(recompensa.tipo_de_recurso_id) ?? "Recurso";
    const marco = tituloDaMissao.get(recompensa.missao_id);
    return {
      id: recompensa.id,
      rotulo: `${tipo} (${recompensa.quantidade})${marco ? ` — marco de ${marco}` : ""}`,
    };
  });
  const declarado = missao.desafio_pratico_kit_apresentado;
  if (declarado && !opcoes.some((opcao) => opcao.id === declarado.recompensa_de_marco_id)) {
    opcoes.unshift({
      id: declarado.recompensa_de_marco_id,
      rotulo: declarado.tipo_de_recurso_nome,
    });
  }
  return opcoes;
}

const TOTAL_DE_ALTERNATIVAS = 4;

// A pergunta ganha `id` quando é gravada — e é o id que a endereça nas
// rotas de correção, de remoção e de imagem. Sem id, ela só existe na tela:
// anexar imagem a uma dessas grava a pergunta antes, num gesto só
// (`RF-09-119`, `RF-09-120`).
interface PerguntaEmEdicao extends PerguntaDoDesbloqueioEntrada {
  id?: string;
}

function perguntaVazia(): PerguntaEmEdicao {
  return { enunciado: "", alternativas: ["", "", "", ""], alternativa_correta: 1 };
}

// O `id` é da tela, não do contrato: `POST /missoes/{id}/desbloqueio` recusa
// campo fora dos previstos, e mandá-lo derrubava com 422 justamente a
// regravação do quiz já declarado — o caminho que o Mestre autor usa para
// corrigir o que escreveu (`RF-09-118`, `RF-09-119`).
function comoEntrada(pergunta: PerguntaEmEdicao): PerguntaDoDesbloqueioEntrada {
  return {
    enunciado: pergunta.enunciado,
    alternativas: pergunta.alternativas,
    alternativa_correta: pergunta.alternativa_correta,
    imagem_referencia: pergunta.imagem_referencia ?? null,
  };
}

function comoEdicao(missao: MissaoDaTrilha): PerguntaEmEdicao[] {
  return missao.perguntas_do_desbloqueio?.length
    ? missao.perguntas_do_desbloqueio.map((pergunta) => ({
        id: pergunta.id,
        enunciado: pergunta.enunciado,
        alternativas: [...pergunta.alternativas],
        alternativa_correta: pergunta.alternativa_correta,
        imagem_referencia: pergunta.imagem_referencia ?? null,
      }))
    : [perguntaVazia()];
}

function emMegabytes(bytes: number): string {
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

// Os mapas de erro, marca e progresso são por **posição** na lista. Remover
// uma pergunta desloca as de baixo, e sem este ajuste a marca de uma
// passaria a aparecer na seguinte.
function semAPosicao<T>(mapa: Record<number, T>, removida: number): Record<number, T> {
  const ajustado: Record<number, T> = {};
  for (const [chave, valor] of Object.entries(mapa)) {
    const posicao = Number(chave);
    if (posicao === removida) continue;
    ajustado[posicao > removida ? posicao - 1 : posicao] = valor;
  }
  return ajustado;
}

// O Mestre autor monta o desafio de desbloqueio — quiz ou prático — que
// abre a missão seguinte para o Guerreiro(a). O quiz tem quantas perguntas
// ele quiser, cada uma com quatro alternativas; declarar de novo substitui
// o anterior, e a missão sem desafio segue publicável (`RF-09-26`,
// `RF-09-117`, `RF-09-118`, `RN-09-43`). O desafio já declarado chega pela
// leitura das trilhas do Mestre e reabre preenchido, em sessão nova
// inclusive (`RF-09-119`).
//
// Na **sondagem** a mesma tela fala outra língua: ela abre a trilha, não a
// missão seguinte, e abre ao ser respondida — o corte de 60% não se aplica
// (`RN-05-46`) e o resultado não define nível (`RN-09-30`). A sondagem é
// sempre quiz, de modo que a escolha de tipo não aparece (`RF-09-81`).
export function DesafioDeDesbloqueio({
  missao,
  onAtualizada,
  missoes = [],
  tiposDeRecurso = [],
  recompensasDeMarco = [],
}: Props) {
  const { sessao, tratarRecusaDeSessao } = useSessao();
  const ehSondagem = missao.e_sondagem;
  const [tipo, definirTipo] = useState<TipoDeDesafioDeDesbloqueio>(
    ehSondagem ? "quiz" : (missao.tipo_do_desafio_de_desbloqueio ?? "quiz"),
  );
  // O prático é uma atividade da missão marcada como prático: o enunciado é
  // o dela, e o ponto é o da tabela da atividade. A atividade em equipe
  // on-line não serve — o prático em equipe é só presencial (`RF-09-155`,
  // `RN-09-68`, `RN-09-70`).
  const [atividadeDoPraticoId, definirAtividadeDoPraticoId] = useState(
    missao.desafio_pratico_atividade_id ?? "",
  );
  const atividadesElegiveis = missao.atividades.filter(
    (atividade) =>
      !(atividade.modalidade !== "individual" && atividade.formato !== "presencial"),
  );
  const praticoLegado =
    missao.tipo_do_desafio_de_desbloqueio === "pratico" &&
    !missao.desafio_pratico_atividade_id;
  const idDaAtividade = useId();
  // Os três do prático reabrem do que a missão trouxe — prático declarado
  // antes de 2026-11-04 chega com os três nulos e abre para ser completado
  // (`RF-09-129` a `RF-09-131`, `RN-09-50`).
  const [formaDeComprovacao, definirFormaDeComprovacao] = useState<FormaDeComprovacao>(
    missao.desafio_pratico_forma_de_comprovacao ?? "imagem",
  );
  const [criterioDeAceite, definirCriterioDeAceite] = useState(
    missao.desafio_pratico_criterio_de_aceite ?? "",
  );
  const [tituloCurto, definirTituloCurto] = useState(
    missao.desafio_pratico_titulo_curto ?? "",
  );
  // O kit reabre do que a missão trouxe e vai em **toda** declaração do
  // prático: declarar de novo substitui o kit, e corrigir o critério nunca
  // pode apagá-lo (`RF-09-141`, design — decisão 2).
  const [kitApresentadoId, definirKitApresentadoId] = useState(
    missao.desafio_pratico_kit_apresentado?.recompensa_de_marco_id ?? "",
  );
  const idDaForma = useId();
  const idDoKit = useId();
  const kits = opcoesDeKit(missao, missoes, tiposDeRecurso, recompensasDeMarco);
  const [perguntas, definirPerguntas] = useState<PerguntaEmEdicao[]>(comoEdicao(missao));
  const [erro, definirErro] = useState<string | null>(null);
  const [enviando, definirEnviando] = useState(false);
  const [gravadoEm, definirGravadoEm] = useState<Date | null>(null);
  // O erro e o progresso do envio são **por pergunta**: a recusa de uma
  // imagem nunca apaga nem esconde o que o Mestre escreveu nas outras.
  const [erroDaImagem, definirErroDaImagem] = useState<Record<number, string>>({});
  const [progressoDaImagem, definirProgressoDaImagem] = useState<
    Record<number, { enviados: number; total: number }>
  >({});
  // Trocar a imagem conserva a referência, que nasce do id da pergunta: sem
  // esta marca a pré-visualização seguiria mostrando a anterior.
  const [versaoDaImagem, definirVersaoDaImagem] = useState<Record<number, number>>({});
  // A gravação é **por pergunta**: cada uma tem a sua marca, o seu erro e o
  // seu estado de envio, para que a recusa de uma nunca alcance as outras
  // (`RF-09-120`, `RN-09-44`).
  const [erroDaPergunta, definirErroDaPergunta] = useState<Record<number, string>>({});
  const [gravadaEm, definirGravadaEm] = useState<Record<number, Date>>({});
  const [gravandoPergunta, definirGravandoPergunta] = useState<Record<number, boolean>>({});

  function alterarPergunta(indice: number, mudanca: Partial<PerguntaEmEdicao>) {
    definirPerguntas((atual) =>
      atual.map((pergunta, posicao) =>
        posicao === indice ? { ...pergunta, ...mudanca } : pergunta,
      ),
    );
  }

  function recusaDoNucleo(erroCapturado: unknown, alternativa: string): string | null {
    if (ehRecusaDeSessao(erroCapturado)) {
      tratarRecusaDeSessao();
      return null;
    }
    return erroCapturado instanceof ErroDaApi ? erroCapturado.message : alternativa;
  }

  // Grava **uma** pergunta: acrescenta quando ela ainda não tem id, corrige
  // quando tem. Devolve a pergunta como o núcleo a gravou — o id inclusive,
  // que muda quando a correção é de pergunta que alguém já respondeu
  // (`RF-09-120`, `RN-05-47`).
  async function gravarPergunta(indice: number): Promise<PerguntaDoDesbloqueio | null> {
    if (!sessao) return null;
    const pergunta = perguntas[indice];
    const entrada = {
      enunciado: pergunta.enunciado,
      alternativas: pergunta.alternativas,
      alternativa_correta: pergunta.alternativa_correta,
    };

    definirErroDaPergunta((atual) => ({ ...atual, [indice]: "" }));
    definirGravandoPergunta((atual) => ({ ...atual, [indice]: true }));
    try {
      const gravada = pergunta.id
        ? await corrigirPerguntaDoDesbloqueio(pergunta.id, entrada, sessao.token)
        : await acrescentarPerguntaDoDesbloqueio(missao.id, entrada, sessao.token);
      alterarPergunta(indice, {
        id: gravada.id,
        imagem_referencia: gravada.imagem_referencia ?? null,
      });
      definirGravadaEm((atual) => ({ ...atual, [indice]: new Date() }));
      return gravada;
    } catch (erroCapturado) {
      const recusa = recusaDoNucleo(
        erroCapturado,
        "Não foi possível gravar esta pergunta. Tente novamente em instantes.",
      );
      if (recusa) definirErroDaPergunta((atual) => ({ ...atual, [indice]: recusa }));
      return null;
    } finally {
      definirGravandoPergunta((atual) => ({ ...atual, [indice]: false }));
    }
  }

  // Pergunta que nunca foi gravada sai só da tela; a gravada sai pelo
  // núcleo, que recusa a remoção da última (`RF-09-120`, `RN-09-43`).
  async function removerPergunta(indice: number) {
    const pergunta = perguntas[indice];
    if (pergunta.id && sessao) {
      try {
        await removerPerguntaDoDesbloqueio(pergunta.id, sessao.token);
      } catch (erroCapturado) {
        const recusa = recusaDoNucleo(
          erroCapturado,
          "Não foi possível remover esta pergunta. Tente novamente em instantes.",
        );
        if (recusa) definirErroDaPergunta((atual) => ({ ...atual, [indice]: recusa }));
        return;
      }
    }
    definirPerguntas((atual) => atual.filter((_, posicao) => posicao !== indice));
    definirErroDaPergunta((atual) => semAPosicao(atual, indice));
    definirErroDaImagem((atual) => semAPosicao(atual, indice));
    definirGravadaEm((atual) => semAPosicao(atual, indice));
    definirVersaoDaImagem((atual) => semAPosicao(atual, indice));
  }

  function alterarAlternativa(indice: number, posicao: number, valor: string) {
    const alternativas = [...perguntas[indice].alternativas];
    alternativas[posicao] = valor;
    alterarPergunta(indice, { alternativas });
  }

  // Anexar e trocar são a mesma operação: o envio confirmado sobrescreve a
  // referência daquela pergunta. O teto e os formatos são conferidos aqui
  // **e** no núcleo — aqui para o Mestre saber na hora, lá porque é o
  // núcleo que decide (`RF-09-119`).
  async function anexarImagem(indice: number, arquivo: File) {
    const pergunta = perguntas[indice];
    if (!sessao) return;
    if (!FORMATOS_DA_IMAGEM_DA_PERGUNTA.includes(arquivo.type)) {
      definirErroDaImagem({
        ...erroDaImagem,
        [indice]:
          `O arquivo é ${arquivo.type || "de formato desconhecido"}. ` +
          `Os formatos aceitos são ${FORMATOS_DA_IMAGEM_DA_PERGUNTA_EM_PORTUGUES}.`,
      });
      return;
    }
    if (arquivo.size > TAMANHO_TETO_DA_IMAGEM_DA_PERGUNTA) {
      definirErroDaImagem({
        ...erroDaImagem,
        [indice]:
          `A imagem tem ${emMegabytes(arquivo.size)} e o limite é ` +
          `${emMegabytes(TAMANHO_TETO_DA_IMAGEM_DA_PERGUNTA)}.`,
      });
      return;
    }

    definirErroDaImagem({ ...erroDaImagem, [indice]: "" });

    // Anexar a pergunta ainda não gravada é um gesto só: a tela grava a
    // pergunta e emenda o envio com o id que voltou. Incompleta, a recusa
    // do núcleo aparece na própria pergunta e nenhum envio é aberto
    // (`RF-09-120`, `RN-09-44`, design — decisão 6).
    let idDaPergunta = pergunta.id;
    if (!idDaPergunta) {
      const gravada = await gravarPergunta(indice);
      if (!gravada) return;
      idDaPergunta = gravada.id;
    }

    try {
      const endereco = await abrirEnvioDaImagemDaPergunta(
        idDaPergunta,
        arquivo.type,
        arquivo.size,
        sessao.token,
      );
      await enviarArquivo(endereco, arquivo, (enviados, total) =>
        definirProgressoDaImagem((atual) => ({ ...atual, [indice]: { enviados, total } })),
      );
      const confirmada = await confirmarEnvioDaImagemDaPergunta(idDaPergunta, sessao.token);
      alterarPergunta(indice, { imagem_referencia: confirmada.imagem_referencia ?? null });
      definirVersaoDaImagem((atual) => ({ ...atual, [indice]: (atual[indice] ?? 0) + 1 }));
    } catch (erroCapturado) {
      const recusa = recusaDoNucleo(
        erroCapturado,
        "Não foi possível enviar a imagem. Tente novamente em instantes.",
      );
      if (recusa) definirErroDaImagem((atual) => ({ ...atual, [indice]: recusa }));
    } finally {
      definirProgressoDaImagem((atual) => {
        const { [indice]: _, ...resto } = atual;
        return resto;
      });
    }
  }

  async function declarar() {
    if (!sessao) return;
    if (tipo === "quiz" && perguntas.length === 0) {
      definirErro("O quiz precisa de ao menos uma pergunta.");
      return;
    }
    if (tipo === "pratico" && !atividadeDoPraticoId) {
      definirErro("Escolha a atividade da missão que é o desafio prático.");
      return;
    }
    definirErro(null);
    definirEnviando(true);
    try {
      const atualizada = await declararDesafioDeDesbloqueio(
        missao.id,
        {
          tipo,
          ...(tipo === "pratico" ? { atividade_do_pratico_id: atividadeDoPraticoId } : {}),
          perguntas: tipo === "quiz" ? perguntas.map(comoEntrada) : null,
          // No quiz os três vão nulos: o núcleo os recusa se chegarem
          // (`RN-09-50`).
          forma_de_comprovacao: tipo === "pratico" ? formaDeComprovacao : null,
          criterio_de_aceite: tipo === "pratico" ? criterioDeAceite : null,
          titulo_curto: tipo === "pratico" ? tituloCurto : null,
          // O quiz nunca manda o kit: o núcleo o recusa no quiz (`RF-09-141`).
          ...(tipo === "pratico" ? { kit_apresentado_id: kitApresentadoId || null } : {}),
        },
        sessao.token,
      );
      definirGravadoEm(new Date());
      definirPerguntas(comoEdicao(atualizada));
      definirKitApresentadoId(
        atualizada.desafio_pratico_kit_apresentado?.recompensa_de_marco_id ?? "",
      );
      onAtualizada(atualizada);
    } catch (erroCapturado) {
      if (ehRecusaDeSessao(erroCapturado)) {
        tratarRecusaDeSessao();
        return;
      }
      // A recusa do núcleo chega por campo e em português: mostrá-la é o que
      // permite ao Mestre corrigir a pergunta em vez de tentar de novo às
      // cegas, como o envio da imagem já faz nesta mesma tela.
      definirErro(
        erroCapturado instanceof ErroDaApi
          ? erroCapturado.message
          : "Não foi possível declarar o desafio. Tente novamente em instantes.",
      );
    } finally {
      definirEnviando(false);
    }
  }

  return (
    <section
      className="desafio-de-desbloqueio"
      aria-label={ehSondagem ? `Sondagem de ${missao.titulo}` : `Desafio de ${missao.titulo}`}
    >
      <p>
        {ehSondagem
          ? "Essa sondagem abre a trilha e mostra a você de onde a turma parte."
          : "Esse desafio é que abre a missão seguinte para o Guerreiro(a)."}
      </p>

      {missao.tipo_do_desafio_de_desbloqueio == null && (
        <Aviso tipo="andamento">
          {ehSondagem
            ? "Esta sondagem ainda não tem perguntas."
            : "Esta missão ainda não tem desafio de desbloqueio."}
        </Aviso>
      )}

      {!ehSondagem && (
        <div className="desafio-de-desbloqueio__tipo">
          <label>
            <input
              type="radio"
              name={`tipo-${missao.id}`}
              checked={tipo === "quiz"}
              onChange={() => definirTipo("quiz")}
            />
            Quiz
          </label>
          <label>
            <input
              type="radio"
              name={`tipo-${missao.id}`}
              checked={tipo === "pratico"}
              onChange={() => definirTipo("pratico")}
            />
            Desafio prático
          </label>
        </div>
      )}

      {tipo === "pratico" && (
        <>
          {praticoLegado && (
            <Aviso tipo="erro">
              Este desafio prático é anterior à regra nova: escolha a atividade da missão que
              ele é. Até lá, ninguém entrega nem é julgado nele.
            </Aviso>
          )}
          <div className="cg-campo">
            <label htmlFor={idDaAtividade}>Atividade que é o desafio prático</label>
            <select
              id={idDaAtividade}
              value={atividadeDoPraticoId}
              onChange={(evento) => definirAtividadeDoPraticoId(evento.target.value)}
            >
              <option value="">Escolha a atividade</option>
              {atividadesElegiveis.map((atividade) => (
                <option key={atividade.id} value={atividade.id}>
                  {atividade.titulo}
                </option>
              ))}
            </select>
          </div>
          <p className="desafio-de-desbloqueio__ajuda">
            {missao.atividades.length === 0
              ? "Esta missão ainda não tem atividade. Cadastre a atividade do desafio no " +
                "bloco Atividades e volte aqui para marcá-la."
              : "O Guerreiro(a) lê o título e a descrição da atividade como enunciado. O " +
                "ponto é o da atividade, lançado quando você julga que cumpriu. Atividade " +
                "em equipe on-line não pode ser o prático: em equipe, só presencial."}
          </p>
          <div className="cg-campo">
            <label htmlFor={idDaForma}>Forma de comprovação aceita</label>
            <select
              id={idDaForma}
              value={formaDeComprovacao}
              onChange={(evento) =>
                definirFormaDeComprovacao(evento.target.value as FormaDeComprovacao)
              }
            >
              {Object.entries(ROTULO_DA_FORMA_DE_COMPROVACAO).map(([valor, rotulo]) => (
                <option key={valor} value={valor}>
                  {rotulo}
                </option>
              ))}
            </select>
          </div>
          <p className="desafio-de-desbloqueio__ajuda">
            É isso que o Guerreiro(a) vai poder entregar como comprovação do que fez.
          </p>
          <Campo
            rotulo="Critério de aceite"
            valor={criterioDeAceite}
            aoAlterar={definirCriterioDeAceite}
          />
          <p className="desafio-de-desbloqueio__ajuda">
            O Guerreiro(a) lê esse critério na hora de entregar, e é por ele que você vai
            julgar. Exemplo: em foto ou vídeo não deve aparecer o rosto da criança, só a
            produção.
          </p>
          <Campo
            rotulo="Título curto"
            valor={tituloCurto}
            aoAlterar={definirTituloCurto}
            maxLength={TETO_DO_TITULO_CURTO}
          />
          <p className="desafio-de-desbloqueio__ajuda">
            É esse título que a vitrine exibe ao lado do nick do Guerreiro(a). No máximo{" "}
            {TETO_DO_TITULO_CURTO} caracteres.
          </p>
          <div className="cg-campo">
            <label htmlFor={idDoKit}>Kit apresentado (opcional)</label>
            <select
              id={idDoKit}
              value={kitApresentadoId}
              onChange={(evento) => definirKitApresentadoId(evento.target.value)}
            >
              <option value="">Nenhum kit</option>
              {kits.map((opcao) => (
                <option key={opcao.id} value={opcao.id}>
                  {opcao.rotulo}
                </option>
              ))}
            </select>
          </div>
          <p className="desafio-de-desbloqueio__ajuda">
            {kits.length === 0
              ? "Esta trilha ainda não tem recompensa para escolher como kit. A recompensa " +
                "se declara no bloco Recompensa pelo desbloqueio."
              : "Escolha o kit recebido como recompensa que este prático apresenta. A " +
                "comprovação aprovada vira o primeiro registro do kit e abre a " +
                "customização dele. É você quem diz o que é kit: camisa e livro não são."}
          </p>
        </>
      )}

      {tipo === "quiz" && (
        <>
          <p className="desafio-de-desbloqueio__corte">
            {ehSondagem
              ? "Aqui não tem passar nem reprovar: a trilha abre assim que o Guerreiro(a) responde."
              : "Passa quem acerta ao menos 60% das perguntas."}
          </p>

          {perguntas.map((pergunta, indice) => (
            <fieldset
              // biome-ignore lint/suspicious/noArrayIndexKey: a pergunta só existe pela posição enquanto não foi gravada
              key={indice}
              className="desafio-de-desbloqueio__pergunta"
            >
              <legend>Pergunta {indice + 1}</legend>

              <Campo
                rotulo={`Enunciado da pergunta ${indice + 1}`}
                valor={pergunta.enunciado}
                aoAlterar={(valor) => alterarPergunta(indice, { enunciado: valor })}
              />

              {Array.from({ length: TOTAL_DE_ALTERNATIVAS }, (_, posicao) => (
                // biome-ignore lint/suspicious/noArrayIndexKey: a lista tem tamanho fixo e não é reordenada
                <div key={posicao} className="desafio-de-desbloqueio__alternativa">
                  <input
                    type="radio"
                    name={`alternativa-correta-${missao.id}-${indice}`}
                    checked={pergunta.alternativa_correta === posicao + 1}
                    onChange={() =>
                      alterarPergunta(indice, { alternativa_correta: posicao + 1 })
                    }
                    aria-label={`Alternativa ${posicao + 1} da pergunta ${indice + 1} é a correta`}
                  />
                  <Campo
                    rotulo={`Alternativa ${posicao + 1} da pergunta ${indice + 1}`}
                    valor={pergunta.alternativas[posicao]}
                    aoAlterar={(valor) => alterarAlternativa(indice, posicao, valor)}
                  />
                </div>
              ))}

              <div className="desafio-de-desbloqueio__imagem">
                <label htmlFor={`imagem-${missao.id}-${indice}`}>
                  Imagem da pergunta {indice + 1} (opcional)
                </label>
                <p className="desafio-de-desbloqueio__limite">
                  Até {emMegabytes(TAMANHO_TETO_DA_IMAGEM_DA_PERGUNTA)}, em{" "}
                  {FORMATOS_DA_IMAGEM_DA_PERGUNTA_EM_PORTUGUES}.
                </p>
                <input
                  id={`imagem-${missao.id}-${indice}`}
                  type="file"
                  accept={FORMATOS_DA_IMAGEM_DA_PERGUNTA.join(",")}
                  onChange={(evento) => {
                    const escolhido = evento.target.files?.[0];
                    if (escolhido) anexarImagem(indice, escolhido);
                  }}
                />
                {progressoDaImagem[indice] && (
                  <p role="status">
                    Enviado{" "}
                    {Math.round(
                      (progressoDaImagem[indice].enviados / progressoDaImagem[indice].total) *
                        100,
                    )}
                    % de {emMegabytes(progressoDaImagem[indice].total)}
                  </p>
                )}
                {pergunta.imagem_referencia && (
                  <>
                    <p className="desafio-de-desbloqueio__com-imagem">
                      Esta pergunta tem imagem.
                    </p>
                    {pergunta.id && (
                      <MidiaDoNucleo
                        key={`${pergunta.id}-${versaoDaImagem[indice] ?? 0}`}
                        id={pergunta.id}
                        buscar={lerImagemDaPergunta}
                        token={sessao?.token ?? null}
                        tipo="imagem"
                        alt={`Imagem da pergunta ${indice + 1}: ${pergunta.enunciado}`}
                        textoDeErro="Essa imagem não abriu agora, mas segue anexada."
                        ampliavel
                      />
                    )}
                    <Botao
                      variante="secundaria"
                      onClick={() => alterarPergunta(indice, { imagem_referencia: null })}
                    >
                      Remover imagem da pergunta {indice + 1}
                    </Botao>
                  </>
                )}
                {erroDaImagem[indice] && <Aviso tipo="erro">{erroDaImagem[indice]}</Aviso>}
              </div>

              {erroDaPergunta[indice] && <Aviso tipo="erro">{erroDaPergunta[indice]}</Aviso>}

              <Botao
                onClick={() => gravarPergunta(indice)}
                desabilitado={gravandoPergunta[indice]}
              >
                {gravandoPergunta[indice] ? "Salvando…" : `Salvar pergunta ${indice + 1}`}
              </Botao>
              <MarcaDeGravacao instante={gravadaEm[indice] ?? null} />

              <Botao variante="secundaria" onClick={() => removerPergunta(indice)}>
                Remover pergunta {indice + 1}
              </Botao>
            </fieldset>
          ))}

          <Botao
            variante="secundaria"
            onClick={() => definirPerguntas([...perguntas, perguntaVazia()])}
          >
            Acrescentar pergunta
          </Botao>
        </>
      )}

      {erro && <Aviso tipo="erro">{erro}</Aviso>}
      <Botao onClick={declarar} desabilitado={enviando}>
        {enviando ? "Salvando…" : "Declarar desafio"}
      </Botao>
      <MarcaDeGravacao instante={gravadoEm} />
    </section>
  );
}
