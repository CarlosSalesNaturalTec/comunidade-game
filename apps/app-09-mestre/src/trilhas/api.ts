import {
  chamarNucleo,
  enviarArquivoEmPartes,
  enviarParteComProgresso,
  lerArquivoDoNucleo,
} from "comum/api";

export type EtapaDoCiclo = "abertura" | "desenvolvimento" | "marcos" | "fechamento";

// O objetivo vai de 1 a 18 e a meta é livre e opcional; quem recusa o
// objetivo fora da faixa é o núcleo (`RF-09-92`, `RF-09-98`).
export interface EtiquetaOds {
  id: string;
  objetivo: number;
  meta: string | null;
  trilha_id: string | null;
  missao_id: string | null;
}

export interface EtiquetaOdsDeclarada {
  objetivo: number;
  meta?: string | null;
}

// A cobertura é sempre da trilha — a união dos objetivos dela e das missões
// dela —, nunca por Guerreiro(a) (`RF-09-94`, `RN-01-24`).
export interface CoberturaOdsDaTrilha {
  objetivos: number[];
  ciclo: string;
}

export interface AtividadeDaMissao {
  id: string;
  missao_id: string;
  titulo: string;
  descricao: string | null;
  modalidade: string;
  formato: string;
  natureza: string;
  producao_esperada: string;
  // O encontro em que a atividade presencial acontece — anulável, e nunca
  // declarado por atividade on-line ou assíncrona (`RF-09-69`, `RF-09-73`).
  aula_id: string | null;
}

export type TipoDeConteudo = "texto" | "imagem" | "link_externo" | "video" | "arquivo";
export type AutoriaDoConteudo = "propria" | "terceiro";

export interface ConteudoDaMissao {
  id: string;
  missao_id: string;
  ordem: number;
  tipo: TipoDeConteudo;
  corpo: string | null;
  endereco: string | null;
  referencia: string | null;
  tamanho: number | null;
  autoria: AutoriaDoConteudo;
  fonte: string | null;
}

export interface BibliografiaDaMissao {
  id: string;
  missao_id: string;
  titulo: string;
  capitulo: string;
  item_patrimonial_id: string | null;
  // A criação nunca aceita nem grava nenhum dos dois (`RF-09-22`,
  // `RF-09-23`); a leitura pública e a leitura das trilhas próprias do
  // Mestre (`GET /trilhas/minhas`) já os devolvem. Nesta última,
  // `disponivel` vem sempre `null` — o Mestre autor não lê como um
  // Guerreiro(a) de um ponto de apoio específico, e a disponibilidade só
  // se determina em relação a um: `null` é "indeterminado", nunca "não
  // disponível" (change
  // `2026-09-15-leitura-de-conteudo-e-bibliografia-pelo-mestre`).
  disponivel?: boolean | null;
  apoiador_nome?: string | null;
}

export type TipoDeDesafioDeDesbloqueio = "quiz" | "pratico";

// A recompensa de marco que o prático apresenta como kit. O núcleo não
// distingue kit de camisa ou livro: vale a declaração do Mestre autor
// (`RF-09-141`).
export interface KitApresentado {
  recompensa_de_marco_id: string;
  tipo_de_recurso_nome: string;
}

// As seis formas de entrega do Guerreiro(a) (documento 02 §4) — no desafio
// prático, o Mestre autor aceita **uma** delas como comprovação
// (`RF-09-129`).
export type FormaDeComprovacao =
  | "texto"
  | "imagem"
  | "audio"
  | "video"
  | "arquivo"
  | "link_externo";

export const ROTULO_DA_FORMA_DE_COMPROVACAO: Record<FormaDeComprovacao, string> = {
  texto: "Texto",
  imagem: "Imagem",
  audio: "Áudio",
  video: "Vídeo",
  arquivo: "Arquivo",
  link_externo: "Link externo",
};

// `RN-09-51`: o título curto é campo próprio e tem teto, porque é ele que a
// vitrine exibe ao lado do nick — o enunciado é texto livre e estouraria a
// linha.
export const TETO_DO_TITULO_CURTO = 60;

// Os seis níveis do território, nessa ordem de contenção (`RF-08-04`,
// PRD-08 §8) — os mesmos da App 03, aqui só para a granularidade exigida do
// desafio de coleta.
export type NivelDoLocal = "comunidade" | "bairro" | "rua" | "condominio" | "bloco" | "quadra";

export const NIVEIS_DO_LOCAL: NivelDoLocal[] = [
  "comunidade",
  "bairro",
  "rua",
  "condominio",
  "bloco",
  "quadra",
];

export type CadenciaDeColeta = "diaria" | "semanal" | "mensal";

export interface DesafioDeColetaDaMissao {
  id: string;
  tipo_de_coleta_id: string;
  cadencia: CadenciaDeColeta;
  vigencia_inicio: string;
  vigencia_fim: string;
  granularidade_exigida: NivelDoLocal;
  registros_que_pontuam_por_periodo: number;
}

export interface MissaoDaTrilha {
  id: string;
  trilha_id: string;
  titulo: string;
  posicao: number;
  nivel_de_dificuldade: number;
  obrigatoria: boolean;
  e_sondagem: boolean;
  etapa_do_ciclo: EtapaDoCiclo;
  cadencia_de_retomada: number[] | null;
  // Os materiais que a aula da missão pede — só nomes, na ordem declarada;
  // lista vazia é missão sem materiais (`RF-09-140`, `RN-09-61`).
  materiais: string[];
  // O desafio que abre a missão seguinte — fato do Guerreiro(a) na trilha,
  // nunca da equipe; declarar de novo substitui o anterior, com as
  // perguntas dele (`RF-09-26`, `RF-09-118`, documento 11 §2.2). O quiz tem
  // quantas perguntas o Mestre quiser; o prático usa só o enunciado.
  //
  // Vem de `GET /trilhas/minhas` **e** da resposta de
  // `declararDesafioDeDesbloqueio`, na mesma forma, para que a tela alimente
  // o mesmo formulário com as duas: é assim que o Mestre autor reabre e
  // corrige o que declarou. As perguntas trazem a alternativa correta e a
  // referência da imagem porque ambas as rotas são exclusivas dele — a
  // leitura pública e a do Guerreiro(a) nunca as trazem. Tipo nulo ou
  // ausente é missão **sem** desafio declarado.
  tipo_do_desafio_de_desbloqueio?: TipoDeDesafioDeDesbloqueio | null;
  // No prático, o enunciado é o da atividade marcada; prático sem marca
  // (`desafio_pratico_atividade_id` nulo) é legado e migra à mão
  // (`RF-09-155`, `RN-09-69`).
  desafio_de_desbloqueio_enunciado?: string | null;
  desafio_pratico_atividade_id?: string | null;
  perguntas_do_desbloqueio?: PerguntaDoDesbloqueio[];
  // Só do prático, e nulos no quiz: a forma que o Mestre aceita, o critério
  // sob o qual vai julgar e o título curto da vitrine (`RF-09-129` a
  // `RF-09-131`). Prático declarado antes de 2026-11-04 vem com os três
  // nulos e segue valendo (`RN-09-50`).
  desafio_pratico_forma_de_comprovacao?: FormaDeComprovacao | null;
  desafio_pratico_criterio_de_aceite?: string | null;
  desafio_pratico_titulo_curto?: string | null;
  // O kit que o prático apresenta — a recompensa de marco da trilha e o nome
  // do tipo de recurso dela. Nulo sem kit e no quiz (`RF-09-141`).
  desafio_pratico_kit_apresentado?: KitApresentado | null;
  atividades: AtividadeDaMissao[];
  // As etiquetas **próprias** da missão: a leitura não cai para as da
  // trilha, ainda que a missão sem etiqueta própria responda por elas nos
  // vínculos (`RF-09-98`, `RF-01-45`).
  etiquetas_ods: EtiquetaOds[];
  // Só vem de `GET /trilhas/minhas` — a leitura pública não traz o desafio
  // de coleta (`RF-09-27`, `RF-09-28`, design — decisão 1). `undefined` é
  // "não veio desta leitura", distinto de lista vazia.
  desafios_de_coleta?: DesafioDeColetaDaMissao[];
  // Vem de `GET /trilhas/minhas`, na mesma forma que a leitura pública já
  // traz, inclusive de trilha em rascunho — é assim que o Mestre autor
  // relê o que já gravou (change
  // `2026-09-15-leitura-de-conteudo-e-bibliografia-pelo-mestre`).
  // `undefined` é "não veio desta leitura", distinto de lista vazia.
  conteudos?: ConteudoDaMissao[];
  bibliografia?: BibliografiaDaMissao[];
}

export interface TrilhaDaLista {
  id: string;
  nome: string;
  objetivo: string;
  area_do_conhecimento: string;
  poder_id: string;
  situacao: string;
  motivo_da_situacao: string | null;
  etiquetas_ods: EtiquetaOds[];
  cobertura_ods: CoberturaOdsDaTrilha;
}

export interface TrilhaDoMestre extends TrilhaDaLista {
  missoes: MissaoDaTrilha[];
  // Vem de `GET /trilhas/minhas`, inclusive de trilha em rascunho: `null` é
  // "esta trilha não tem culminância", dito pelo núcleo e não suposto pela
  // tela. Antes o campo só existia depois de o Mestre declarar na sessão
  // corrente, e ao reabrir a trilha a tela afirmava que nunca houve
  // culminância — oferecendo declarar de novo sobre um formulário vazio, o
  // que substitui a anterior e perde o critério já escrito.
  culminancia: CulminanciaDaTrilha | null;
}

export type ModalidadeDaCulminancia = "individual" | "em_equipe";

export interface CulminanciaDaTrilha {
  id: string;
  trilha_id: string;
  descricao: string;
  modalidade: ModalidadeDaCulminancia;
  criterio_de_validacao: string;
}

// `GET /trilhas/minhas` já traz missões e atividades aninhadas — o PRD-09
// §9 não declara rota própria para nenhuma das duas (design — decisão 2).
export function listarMinhasTrilhas(token: string): Promise<TrilhaDoMestre[]> {
  return chamarNucleo<TrilhaDoMestre[]>("/v1/trilhas/minhas", { token });
}

export interface CriarTrilhaEntrada {
  nome: string;
  objetivo: string;
  area_do_conhecimento: string;
  poder_id: string;
}

export function criarTrilha(
  entrada: CriarTrilhaEntrada,
  token: string,
): Promise<TrilhaDaLista> {
  return chamarNucleo<TrilhaDaLista>("/v1/trilhas", {
    metodo: "POST",
    corpo: entrada,
    token,
  });
}

export interface CriarMissaoEntrada {
  titulo: string;
  posicao: number;
  nivel_de_dificuldade: number;
  obrigatoria: boolean;
  etapa_do_ciclo: EtapaDoCiclo;
  e_sondagem?: boolean;
  materiais?: string[];
}

export function criarMissao(
  idDaTrilha: string,
  entrada: CriarMissaoEntrada,
  token: string,
): Promise<MissaoDaTrilha> {
  return chamarNucleo<MissaoDaTrilha>(`/v1/trilhas/${idDaTrilha}/missoes`, {
    metodo: "POST",
    corpo: entrada,
    token,
  });
}

// Os seis campos são opcionais: o que não vier conserva o valor gravado. A
// posição não está aqui — muda só por `moverMissao` (`RF-09-136`). Os
// materiais substituem a lista inteira, e lista vazia a apaga (`RF-09-140`).
export interface CorrigirMissaoEntrada {
  titulo?: string;
  nivel_de_dificuldade?: number;
  obrigatoria?: boolean;
  etapa_do_ciclo?: EtapaDoCiclo;
  e_sondagem?: boolean;
  materiais?: string[];
}

// A correção diz a situação da trilha depois dela: desmarcar a sondagem de
// trilha publicada a tira do ar no mesmo ato (`RN-09-59`).
export interface CorrecaoDaMissao {
  missao: MissaoDaTrilha;
  situacao_da_trilha: string;
  motivo_da_situacao: string | null;
}

export function corrigirMissao(
  idDaMissao: string,
  entrada: CorrigirMissaoEntrada,
  token: string,
): Promise<CorrecaoDaMissao> {
  return chamarNucleo<CorrecaoDaMissao>(`/v1/missoes/${idDaMissao}`, {
    metodo: "PATCH",
    corpo: entrada,
    token,
  });
}

// Troca a posição com a vizinha da sequência da trilha e devolve as duas que
// trocaram; o extremo e a sondagem são recusados pelo núcleo (`RF-09-137`,
// `RN-09-57`).
export function moverMissao(
  idDaMissao: string,
  direcao: DirecaoDoMovimento,
  token: string,
): Promise<{ missoes: MissaoDaTrilha[] }> {
  return chamarNucleo<{ missoes: MissaoDaTrilha[] }>(`/v1/missoes/${idDaMissao}/ordem`, {
    metodo: "POST",
    corpo: { direcao },
    token,
  });
}

// Carimba a missão: ela e o que é dela saem da trilha, as seguintes sobem uma
// posição e o já feito pelos Guerreiros(as) fica guardado. Devolve as que
// subiram e a situação da trilha — a exclusão que tira trava da trilha
// publicada a despublica (`RF-09-138`, `RN-09-58`, `RN-09-59`).
export interface ExclusaoDaMissao {
  missoes: MissaoDaTrilha[];
  situacao_da_trilha: string;
  motivo_da_situacao: string | null;
}

export function excluirMissao(idDaMissao: string, token: string): Promise<ExclusaoDaMissao> {
  return chamarNucleo<ExclusaoDaMissao>(`/v1/missoes/${idDaMissao}`, {
    metodo: "DELETE",
    token,
  });
}

export interface CriarAtividadeEntrada {
  titulo: string;
  descricao?: string;
  modalidade: string;
  formato: string;
  natureza: string;
  producao_esperada: string;
  aula_id?: string;
}

export function criarAtividade(
  idDaMissao: string,
  entrada: CriarAtividadeEntrada,
  token: string,
): Promise<AtividadeDaMissao> {
  return chamarNucleo<AtividadeDaMissao>(`/v1/missoes/${idDaMissao}/atividades`, {
    metodo: "POST",
    corpo: entrada,
    token,
  });
}

// A natureza e a aula **não** são campos da correção: a natureza é porta de
// elegibilidade (Quiz ao Vivo, badge de valores e causas) e trocá-la é remover
// a atividade e cadastrar outra (`RN-09-49`); a aula se declara na criação, e
// sair do presencial a limpa no núcleo (`RN-09-48`). Campo omitido conserva o
// valor gravado.
export interface CorrigirAtividadeEntrada {
  titulo?: string;
  descricao?: string | null;
  modalidade?: string;
  formato?: string;
  producao_esperada?: string;
}

export function corrigirAtividade(
  idDaAtividade: string,
  entrada: CorrigirAtividadeEntrada,
  token: string,
): Promise<AtividadeDaMissao> {
  return chamarNucleo<AtividadeDaMissao>(`/v1/atividades/${idDaAtividade}`, {
    metodo: "PATCH",
    corpo: entrada,
    token,
  });
}

// Carimba a atividade: ela sai da leitura e o fato já gravado — Resultado,
// produção, partida, ocorrência — permanece apontando para ela (`RN-09-47`).
// Recusado com 422 enquanto houver partida de quiz aberta.
export function removerAtividade(idDaAtividade: string, token: string): Promise<void> {
  return chamarNucleo<void>(`/v1/atividades/${idDaAtividade}`, {
    metodo: "DELETE",
    token,
  });
}

export interface FatosDaAtividade {
  resultados: number;
  producoes: number;
  partidas_de_quiz: number;
  partidas_abertas: number;
  ocorrencias_de_conduta: number;
  equipes_com_ela_corrente: number;
}

// Buscado **no clique de remover**, nunca ao abrir a tela da trilha: contar
// cinco tabelas por atividade em toda abertura seria pagar pela remoção que
// quase nunca acontece (`RN-09-46`, `RF-09-128`).
export function fatosDaAtividade(
  idDaAtividade: string,
  token: string,
): Promise<FatosDaAtividade> {
  return chamarNucleo<FatosDaAtividade>(`/v1/atividades/${idDaAtividade}/fatos`, {
    metodo: "GET",
    token,
  });
}

// `cadenciaDeRetomada` nulo deixa a missão sem retomada — o caminho que
// `RF-09-83` exige preservar (design — decisão 4).
export function declararCadenciaDeRetomada(
  idDaMissao: string,
  cadenciaDeRetomada: number[] | null,
  token: string,
): Promise<MissaoDaTrilha> {
  return chamarNucleo<MissaoDaTrilha>(`/v1/missoes/${idDaMissao}/retomada`, {
    metodo: "POST",
    corpo: { cadencia_de_retomada: cadenciaDeRetomada },
    token,
  });
}

interface AbrirEnvioSaida {
  endereco_da_sessao: string;
}

export interface PerguntaDoDesbloqueioEntrada {
  enunciado: string;
  alternativas: string[];
  alternativa_correta: number;
  // Devolver a referência conserva a imagem; omiti-la a remove. É assim que
  // corrigir o texto do quiz não custa reenviar arquivo (`RF-09-119`).
  imagem_referencia?: string | null;
}

export interface PerguntaDoDesbloqueio extends PerguntaDoDesbloqueioEntrada {
  id: string;
  ordem: number;
}

// A imagem da pergunta tem lista e teto próprios, menores que os do
// conteúdo da missão: o quiz é lido no aparelho do Guerreiro(a), muitas
// vezes em rede fraca (`RF-09-119`, `RF-09-115`, documento 03 §11).
export const FORMATOS_DA_IMAGEM_DA_PERGUNTA = ["image/jpeg", "image/png", "image/webp"];
export const FORMATOS_DA_IMAGEM_DA_PERGUNTA_EM_PORTUGUES = "JPG, PNG e WebP";
export const TAMANHO_TETO_DA_IMAGEM_DA_PERGUNTA = 1024 * 1024;

// Abre a sessão retomável da imagem — a recusa por formato ou tamanho
// acontece aqui, antes de qualquer byte (`RF-09-119`).
export function abrirEnvioDaImagemDaPergunta(
  idDaPergunta: string,
  tipoMime: string,
  tamanhoDeclarado: number,
  token: string,
): Promise<string> {
  return chamarNucleo<AbrirEnvioSaida>(`/v1/perguntas-do-desbloqueio/${idDaPergunta}/imagem`, {
    metodo: "POST",
    corpo: { tipo_mime: tipoMime, tamanho_declarado: tamanhoDeclarado },
    token,
  }).then((saida) => saida.endereco_da_sessao);
}

// Só depois desta chamada a pergunta passa a ter imagem (`RF-09-119`).
export function confirmarEnvioDaImagemDaPergunta(
  idDaPergunta: string,
  token: string,
): Promise<PerguntaDoDesbloqueio> {
  return chamarNucleo<PerguntaDoDesbloqueio>(
    `/v1/perguntas-do-desbloqueio/${idDaPergunta}/imagem`,
    { metodo: "PATCH", token },
  );
}

// Os bytes vêm do núcleo, não de `<img src>`: toda rota sob `/v1` exige a
// chave da aplicação em cabeçalho (`RF-09-119`, design — decisão 6).
export function lerImagemDaPergunta(idDaPergunta: string, token: string): Promise<Blob> {
  return lerArquivoDoNucleo(`/v1/perguntas-do-desbloqueio/${idDaPergunta}/imagem`, { token });
}

// O que a escrita de uma pergunta isolada manda: só os três campos do
// texto. A imagem não vai aqui — ela é endereçada pelo id da pergunta, nas
// rotas próprias, e é isso que faz corrigir o texto nunca mexer nela
// (`RF-09-120`, design — decisão 2).
export interface PerguntaDoDesbloqueioEscritaEntrada {
  enunciado: string;
  alternativas: string[];
  alternativa_correta: number;
}

// Acrescenta uma pergunta ao fim do quiz sem tocar nas demais. A primeira
// pergunta de uma missão sem desafio declarado a torna quiz; a missão de
// desafio prático recusa (`RF-09-120`, `RN-09-44`).
export function acrescentarPerguntaDoDesbloqueio(
  idDaMissao: string,
  entrada: PerguntaDoDesbloqueioEscritaEntrada,
  token: string,
): Promise<PerguntaDoDesbloqueio> {
  return chamarNucleo<PerguntaDoDesbloqueio>(
    `/v1/missoes/${idDaMissao}/perguntas-do-desbloqueio`,
    { metodo: "POST", corpo: entrada, token },
  );
}

// Corrige uma pergunta sem tocar nas demais. A resposta traz a pergunta
// **como ficou**, id inclusive: corrigir pergunta que alguém já respondeu
// nasce em linha nova, e é por ela que a tela sabe o id que passou a valer
// (`RF-09-120`, `RN-05-47`).
export function corrigirPerguntaDoDesbloqueio(
  idDaPergunta: string,
  entrada: PerguntaDoDesbloqueioEscritaEntrada,
  token: string,
): Promise<PerguntaDoDesbloqueio> {
  return chamarNucleo<PerguntaDoDesbloqueio>(`/v1/perguntas-do-desbloqueio/${idDaPergunta}`, {
    metodo: "PUT",
    corpo: entrada,
    token,
  });
}

// Tira a pergunta do quiz. Remover a única é recusado pelo núcleo, porque
// quiz sem nenhuma pergunta é o que `RN-09-43` já recusa (`RF-09-120`).
export function removerPerguntaDoDesbloqueio(
  idDaPergunta: string,
  token: string,
): Promise<void> {
  return chamarNucleo<void>(`/v1/perguntas-do-desbloqueio/${idDaPergunta}`, {
    metodo: "DELETE",
    token,
  });
}

export interface DeclararDesafioDeDesbloqueioEntrada {
  tipo: TipoDeDesafioDeDesbloqueio;
  // O quiz manda `perguntas`, uma ou mais; o prático marca uma atividade da
  // missão, cujo título e descrição são o enunciado (`RF-09-118`,
  // `RF-09-155`).
  atividade_do_pratico_id?: string | null;
  perguntas?: PerguntaDoDesbloqueioEntrada[] | null;
  // Os três do prático. O núcleo os exige no prático e os recusa no quiz,
  // com a mensagem por campo (`RN-09-50`).
  forma_de_comprovacao?: FormaDeComprovacao | null;
  criterio_de_aceite?: string | null;
  titulo_curto?: string | null;
  // Opcional, só do prático: declarar de novo substitui o kit, inclusive por
  // nenhum, de modo que a tela o reenvia a cada declaração (`RF-09-141`).
  kit_apresentado_id?: string | null;
}

// Só o Mestre autor declara — a posse, a exigência de ao menos uma pergunta
// no quiz e a substituição do desafio anterior já são do núcleo
// (`RF-09-26`, `RF-09-117`, `RF-09-118`, `RN-09-43`).
export function declararDesafioDeDesbloqueio(
  idDaMissao: string,
  entrada: DeclararDesafioDeDesbloqueioEntrada,
  token: string,
): Promise<MissaoDaTrilha> {
  return chamarNucleo<MissaoDaTrilha>(`/v1/missoes/${idDaMissao}/desbloqueio`, {
    metodo: "POST",
    corpo: entrada,
    token,
  });
}

/** O que ficou gravado da entrega do Guerreiro(a). `tipo_do_arquivo` é o que
 * diz à bancada se exibe, se toca ou se oferece abrir — a forma declarada não
 * diz o formato (`RF-09-132`, `RF-05-93`). */
export interface ComprovacaoEntregue {
  forma: FormaDeComprovacao | null;
  comprovacao: string | null;
  entrega_presencial: boolean;
  tem_arquivo: boolean;
  tipo_do_arquivo: string | null;
}

export interface DesbloqueioPendente {
  id: string;
  guerreiro_id: string;
  guerreiro_nome: string | null;
  missao_id: string;
  missao_titulo: string;
  momento: string;
  // A produção entregue e o critério que o próprio Mestre escreveu para
  // julgar por ele: sem os dois, ele julga às cegas (`RF-09-132`).
  criterio_de_aceite: string | null;
  comprovacao_entregue: ComprovacaoEntregue | null;
  // O prático é a atividade marcada; o legado, sem marca, não se julga até o
  // Mestre marcá-la. A declaração da equipe da aula vem num item só, com os
  // integrantes declarados, e é julgada num ato (`RF-09-156`, `RN-09-69`).
  atividade_titulo?: string | null;
  legado?: boolean;
  equipe_id?: string | null;
  integrantes?: { guerreiro_id: string; guerreiro_nome: string | null }[];
}

// As declarações de desafio prático ainda não julgadas, só das trilhas do
// Mestre autor em sessão (`RF-09-26`, `RF-09-117`).
export function listarDesbloqueiosPendentes(token: string): Promise<DesbloqueioPendente[]> {
  return chamarNucleo<DesbloqueioPendente[]>("/v1/missoes/desbloqueios-pendentes", { token });
}

/** Os bytes da comprovação, servidos ao Mestre autor porque é quem julga
 * (`RF-05-93`). */
export function lerComprovacaoDoPratico(
  idDaMissao: string,
  idDoGuerreiro: string,
  token: string,
): Promise<Blob> {
  return lerArquivoDoNucleo(
    `/v1/missoes/${idDaMissao}/desbloqueios/${idDoGuerreiro}/comprovacao`,
    { token },
  );
}

/** Os **dois vereditos** e o motivo, num ato só (`RF-09-133`, `RF-09-134`). */
export interface JulgamentoDoPratico {
  cumpriu: boolean;
  publicavel: boolean;
  motivo: string | null;
  julgado_em: string | null;
  // As recompensas que a aprovação entregou no mesmo ato; vazia quando nada
  // foi entregue — falta de lastro ou quem julga sem vínculo com a comunidade
  // (`RF-09-146`, `RN-09-63`). Opcional porque a leitura do percurso a omite.
  recompensas_entregues?: string[];
}

// Cumprido, a missão seguinte abre para aquele Guerreiro(a) e o Resultado da
// atividade marcada é lançado com o desfecho; recusado, a declaração
// **permanece** com o motivo e ele entrega de novo, sem limite e sem punição
// (`RF-09-133`, `RN-09-54`, `RN-05-20`).
export function julgarDesafioPratico(
  idDaMissao: string,
  idDoGuerreiro: string,
  veredito: {
    cumpriu: boolean;
    publicavel: boolean;
    motivo: string | null;
    // O desfecho da atividade marcada, exigido no cumpriu: é ele que define o
    // ponto do Resultado lançado no julgamento (`RN-09-68`).
    desfecho?: string | null;
  },
  token: string,
): Promise<JulgamentoDoPratico> {
  return chamarNucleo<JulgamentoDoPratico>(
    `/v1/missoes/${idDaMissao}/desbloqueios/${idDoGuerreiro}/julgamento`,
    {
      metodo: "POST",
      corpo: veredito,
      token,
    },
  );
}

export interface DeclararCulminanciaEntrada {
  descricao: string;
  modalidade: ModalidadeDaCulminancia;
  criterio_de_validacao: string;
}

// Privativa do Mestre autor; a segunda declaração substitui a anterior, e
// não cria uma segunda culminância (`RF-09-29`, `RF-09-30`).
export function declararCulminancia(
  idDaTrilha: string,
  entrada: DeclararCulminanciaEntrada,
  token: string,
): Promise<CulminanciaDaTrilha> {
  return chamarNucleo<CulminanciaDaTrilha>(`/v1/trilhas/${idDaTrilha}/culminancia`, {
    metodo: "POST",
    corpo: entrada,
    token,
  });
}

// Publica ou republica, a partir de rascunho ou despublicada — a mesma
// rota para as duas origens (`RF-09-05`, `RF-09-11`).
export function publicarTrilha(idDaTrilha: string, token: string): Promise<TrilhaDaLista> {
  return chamarNucleo<TrilhaDaLista>(`/v1/trilhas/${idDaTrilha}/publicacao`, {
    metodo: "POST",
    token,
  });
}

// As duas rotas recebem a **lista completa** e substituem o conjunto do
// alvo: o que estava é apagado, o que veio é gravado. Lista vazia deixa o
// alvo sem etiqueta, situação legal no Ciclo 01 (`RF-09-92`, `RF-09-93`).
export function substituirEtiquetasOdsDaTrilha(
  idDaTrilha: string,
  etiquetas: EtiquetaOdsDeclarada[],
  token: string,
): Promise<EtiquetaOds[]> {
  return chamarNucleo<EtiquetaOds[]>(`/v1/trilhas/${idDaTrilha}/ods`, {
    metodo: "POST",
    corpo: { etiquetas },
    token,
  });
}

// Escopada à missão: nunca alcança as etiquetas da trilha (`RF-09-98`).
export function substituirEtiquetasOdsDaMissao(
  idDaMissao: string,
  etiquetas: EtiquetaOdsDeclarada[],
  token: string,
): Promise<EtiquetaOds[]> {
  return chamarNucleo<EtiquetaOds[]>(`/v1/missoes/${idDaMissao}/ods`, {
    metodo: "POST",
    corpo: { etiquetas },
    token,
  });
}

// `ordem` não entra: o núcleo a atribui, posterior à dos conteúdos que a
// missão já tem — e recusa com 422 quem a mandar. Enquanto o cliente a
// declarava, declarava sempre 1, e os conteúdos da missão empatavam
// (`RF-09-126`).
export interface CriarConteudoEntrada {
  tipo: TipoDeConteudo;
  corpo?: string;
  endereco?: string;
  autoria: AutoriaDoConteudo;
  fonte?: string;
}

// Redeclara os campos mutáveis — o tipo e o arquivo não se trocam, e para
// isso o caminho é remover e cadastrar outro (`RF-09-123`, `RN-09-45`).
export interface CorrigirConteudoEntrada {
  corpo?: string;
  endereco?: string;
  autoria: AutoriaDoConteudo;
  fonte?: string;
}

export type DirecaoDoMovimento = "cima" | "baixo";

// A autoria estrita, a coerência de cada tipo e a fonte do terceiro já são
// do núcleo (`RF-09-14`, `RF-09-15`, `RF-09-24`).
export function criarConteudo(
  idDaMissao: string,
  entrada: CriarConteudoEntrada,
  token: string,
): Promise<ConteudoDaMissao> {
  return chamarNucleo<ConteudoDaMissao>(`/v1/missoes/${idDaMissao}/conteudos`, {
    metodo: "POST",
    corpo: entrada,
    token,
  });
}

// A autoria estrita e as recusas de coerência do tipo são as mesmas da
// criação; vale em qualquer situação da trilha, publicada inclusive
// (`RF-09-123`).
export function corrigirConteudo(
  idDoConteudo: string,
  entrada: CorrigirConteudoEntrada,
  token: string,
): Promise<ConteudoDaMissao> {
  return chamarNucleo<ConteudoDaMissao>(`/v1/conteudos/${idDoConteudo}`, {
    metodo: "PATCH",
    corpo: entrada,
    token,
  });
}

// Apaga o conteúdo e, havendo arquivo confirmado, os bytes dele
// (`RF-09-124`).
export function removerConteudo(idDoConteudo: string, token: string): Promise<void> {
  return chamarNucleo<void>(`/v1/conteudos/${idDoConteudo}`, {
    metodo: "DELETE",
    token,
  });
}

// Troca a ordem com a do vizinho no sentido pedido; o extremo é recusado
// pelo núcleo, em linguagem simples (`RF-09-126`).
export function moverConteudo(
  idDoConteudo: string,
  direcao: DirecaoDoMovimento,
  token: string,
): Promise<ConteudoDaMissao> {
  return chamarNucleo<ConteudoDaMissao>(`/v1/conteudos/${idDoConteudo}/ordem`, {
    metodo: "POST",
    corpo: { direcao },
    token,
  });
}

// Abre a sessão retomável — a recusa por formato ou por tamanho acontece
// aqui, antes de qualquer byte ser enviado (`RF-09-16` a `RF-09-19`,
// `RF-09-115`).
export function abrirEnvio(
  idDoConteudo: string,
  tipoMime: string,
  tamanhoDeclarado: number,
  token: string,
): Promise<string> {
  return chamarNucleo<AbrirEnvioSaida>(`/v1/conteudos/${idDoConteudo}/arquivo`, {
    metodo: "POST",
    corpo: { tipo_mime: tipoMime, tamanho_declarado: tamanhoDeclarado },
    token,
  }).then((saida) => saida.endereco_da_sessao);
}

// Só depois desta chamada o conteúdo passa a servir bytes — o núcleo
// consulta o armazenamento pelo tamanho real antes de gravar a referência
// (`RF-09-16`, `RF-09-17`).
export function confirmarEnvio(
  idDoConteudo: string,
  token: string,
): Promise<ConteudoDaMissao> {
  return chamarNucleo<ConteudoDaMissao>(`/v1/conteudos/${idDoConteudo}/arquivo`, {
    metodo: "PATCH",
    token,
  });
}

// Consulta o quanto a sessão já recebeu, sem enviar bytes — o que sustenta
// a retomada depois de recarregar a página no meio do envio (`RF-09-19`).
export async function consultarProgressoDaSessao(
  enderecoDaSessao: string,
  tamanhoDoArquivo: number,
): Promise<number> {
  const resultado = await enviarParteComProgresso(
    enderecoDaSessao,
    new Blob([]),
    `bytes */${tamanhoDoArquivo}`,
    () => {},
  );
  return resultado.bytesRecebidos;
}

// Envia o arquivo em partes, retomando de `posicaoInicial` — uma queda de
// rede no meio de uma parte é resolvida enviando a mesma parte de novo, e
// uma queda entre partes é resolvida por `consultarProgressoDaSessao`
// antes de chamar esta função de novo (`RF-09-19`).
export function enviarArquivo(
  enderecoDaSessao: string,
  arquivo: File,
  aoProgredir: (bytesEnviados: number, total: number) => void,
  posicaoInicial = 0,
): Promise<void> {
  return enviarArquivoEmPartes(enderecoDaSessao, arquivo, aoProgredir, posicaoInicial);
}

// Os bytes do arquivo vêm do núcleo, não de `<img src>`: toda rota sob
// `/v1` exige a chave da aplicação em cabeçalho (`RF-09-25`, `RF-05-11`,
// design — decisão 6). Quem chama é responsável por liberar a URL de
// objeto que criar a partir do blob.
export function lerArquivoDoConteudo(idDoConteudo: string, token: string): Promise<Blob> {
  return lerArquivoDoNucleo(`/v1/conteudos/${idDoConteudo}/arquivo`, { token });
}

export interface CriarBibliografiaEntrada {
  titulo: string;
  capitulo: string;
  item_patrimonial_id?: string;
}

// O exemplar é opcional; o Apoiador creditado nunca é digitado — deriva na
// leitura pública (`RF-09-21` a `RF-09-23`).
export function criarBibliografia(
  idDaMissao: string,
  entrada: CriarBibliografiaEntrada,
  token: string,
): Promise<BibliografiaDaMissao> {
  return chamarNucleo<BibliografiaDaMissao>(`/v1/missoes/${idDaMissao}/bibliografia`, {
    metodo: "POST",
    corpo: entrada,
    token,
  });
}

export interface ExemplarDoAcervo {
  id: string;
  titulo: string;
  numero_de_tombo: string;
  ponto_de_apoio_id: string;
}

// Alimenta só o seletor da bibliografia — a gestão completa do acervo é do
// PRD-07 (`RF-09-21`).
export function listarAcervo(token: string): Promise<ExemplarDoAcervo[]> {
  return chamarNucleo<ExemplarDoAcervo[]>("/v1/itens-patrimoniais", { token });
}

export type FormaDeRegistroDeColeta = "numero" | "foto" | "video";

export interface TipoDeColeta {
  id: string;
  nome: string;
  forma_de_registro: FormaDeRegistroDeColeta;
  unidade: string | null;
  faixa_minima: number | null;
  faixa_maxima: number | null;
  ativo: boolean;
}

interface PaginaDeTiposDeColeta {
  itens: TipoDeColeta[];
  proximo_cursor: string | null;
}

// Só para o Mestre escolher o tipo ao declarar o desafio — o cadastro do
// catálogo é privativo do Admin (`RF-09-27`, `RF-08-05`).
export function listarTiposDeColeta(token: string): Promise<TipoDeColeta[]> {
  return chamarNucleo<PaginaDeTiposDeColeta>("/v1/tipos-de-coleta", { token }).then(
    (pagina) => pagina.itens,
  );
}

export interface CriarDesafioDeColetaEntrada {
  missao_id: string;
  tipo_de_coleta_id: string;
  cadencia: CadenciaDeColeta;
  vigencia_inicio: string;
  vigencia_fim: string;
  granularidade_exigida: NivelDoLocal;
  registros_que_pontuam_por_periodo: number;
}

// A escrita é a rota do PRD-08 já existente — nenhuma regra de coleta nasce
// na App 09 (`RF-09-27`, `RF-09-28`).
export function criarDesafioDeColeta(
  entrada: CriarDesafioDeColetaEntrada,
  token: string,
): Promise<DesafioDeColetaDaMissao> {
  return chamarNucleo<DesafioDeColetaDaMissao>("/v1/desafios-de-coleta", {
    metodo: "POST",
    corpo: entrada,
    token,
  });
}

// A duplicação é sempre de quem pede — bem comum sob CC BY-SA, mesmo quando
// a origem é de outro Mestre (`RF-09-13`).
export function duplicarTrilha(idDaTrilha: string, token: string): Promise<TrilhaDaLista> {
  return chamarNucleo<TrilhaDaLista>(`/v1/trilhas/${idDaTrilha}/duplicacao`, {
    metodo: "POST",
    token,
  });
}

// A série vista pelo Mestre autor do desafio: o núcleo diz só se há sensor
// com credencial ativa, nunca qual (`RF-09-154`).
export interface SerieDoDesafio {
  id: string;
  nick_do_coletor: string;
  local_id: string;
  rotulo_do_local: string;
  estado: string;
  aberta_em: string;
  tem_credencial_ativa: boolean;
}

interface PaginaDeSeriesDoDesafio {
  itens: SerieDoDesafio[];
  proximo_cursor: string | null;
}

// Uma página basta para a turma de uma comunidade; o teto é o do contrato de
// listagem do núcleo (`RF-01-28`).
export async function consultarSeriesDoDesafio(
  idDoDesafio: string,
  token: string,
): Promise<SerieDoDesafio[]> {
  const pagina = await chamarNucleo<PaginaDeSeriesDoDesafio>(
    `/v1/desafios-de-coleta/${idDoDesafio}/series?tamanho=100`,
    { token },
  );
  return pagina.itens;
}

// O segredo chega uma única vez, nesta resposta, e só vai para o `config.h`
// (`RF-09-152`, `RN-09-67`).
export interface CredencialDoSensorEmitida {
  id: string;
  identificador: string;
  segredo: string;
}

export function emitirCredencialDoSensor(
  entrada: { serie_de_coleta_id: string; identificador: string; trilha_id: string },
  token: string,
): Promise<CredencialDoSensorEmitida> {
  return chamarNucleo<CredencialDoSensorEmitida>("/v1/credenciais/dispositivo", {
    metodo: "POST",
    corpo: entrada,
    token,
  });
}
