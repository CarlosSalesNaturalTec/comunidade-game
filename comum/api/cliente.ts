import type { CorpoDeErro } from "./tipos";

const NOME_DO_CABECALHO_DA_CHAVE = "X-Chave-Aplicacao";
const NOME_DO_CABECALHO_DE_SESSAO = "Authorization";

/** O corpo de erro único do PRD-01, com os dois cabeçalhos sempre presentes
 * em toda chamada (`RF-01-02`, `RN-01-32`). */
export class ErroDaApi extends Error {
  readonly status: number;
  readonly codigo: string;
  readonly campo?: string;
  readonly sugestoes?: string[];
  /** Só o freio por origem leva este cabeçalho — o tempo de espera em
   * segundos que a tela mostra em linguagem simples (`RF-01-65`,
   * `RF-14-06`). */
  readonly tempoDeEsperaEmSegundos?: number;

  constructor(status: number, corpo: CorpoDeErro, tempoDeEsperaEmSegundos?: number) {
    super(corpo.mensagem);
    this.status = status;
    this.codigo = corpo.codigo;
    this.campo = corpo.campo;
    this.sugestoes = corpo.sugestoes;
    this.tempoDeEsperaEmSegundos = tempoDeEsperaEmSegundos;
  }
}

// A recusa da chave e a recusa da sessão são credenciais independentes
// (`RN-01-34`) e a tela decide diferente para cada uma: chave recusada é
// falha de implantação, sessão recusada devolve à entrada (design —
// Decisions).
const CODIGO_DE_RECUSA_DE_CHAVE = "chave_invalida";
const CODIGOS_DE_RECUSA_DE_SESSAO = new Set(["sessao_ausente", "sessao_invalida"]);
// A troca de senha provisória também recusa `GET /v1/eu` com 403 — não é
// sessão inválida, é sessão presa até a troca (`RF-01-12`, `RF-14-09`,
// documento 03 §1.1). Quem chama distingue as três para decidir a tela.
const CODIGO_DE_TROCA_DE_SENHA_PENDENTE = "troca_de_senha_pendente";

export function ehRecusaDeChave(erro: unknown): erro is ErroDaApi {
  return erro instanceof ErroDaApi && erro.codigo === CODIGO_DE_RECUSA_DE_CHAVE;
}

export function ehRecusaDeSessao(erro: unknown): erro is ErroDaApi {
  return erro instanceof ErroDaApi && CODIGOS_DE_RECUSA_DE_SESSAO.has(erro.codigo);
}

export function ehTrocaDeSenhaPendente(erro: unknown): erro is ErroDaApi {
  return erro instanceof ErroDaApi && erro.codigo === CODIGO_DE_TROCA_DE_SENHA_PENDENTE;
}

interface ConfiguracaoDeAcesso {
  chaveDeAplicacao: string;
  urlDoNucleo: string;
}

// A chave e a URL não vêm embutidas em `comum/` — cada aplicação as declara
// e chama esta função uma vez, no `main.tsx`, antes de renderizar (design —
// decisão 6). Sem isso, `chamarNucleo` falha explícito em vez de partir com
// cabeçalho de chave vazio.
let configuracao: ConfiguracaoDeAcesso | null = null;

export function configurarAcessoAoNucleo(config: ConfiguracaoDeAcesso): void {
  configuracao = config;
}

function obterConfiguracao(): ConfiguracaoDeAcesso {
  if (!configuracao) {
    throw new Error(
      "chamarNucleo foi chamado antes de configurarAcessoAoNucleo — configure o acesso " +
        "ao núcleo no main.tsx da aplicação antes de renderizar.",
    );
  }
  return configuracao;
}

interface OpcoesDeChamada {
  metodo?: "GET" | "POST" | "PUT" | "PATCH" | "DELETE";
  corpo?: unknown;
  formulario?: FormData;
  token?: string | null;
}

// `formulario` serve as rotas que aceitam `multipart/form-data` — hoje só
// `POST /aportes` — sem mudar o contrato de quem já chama com `corpo`
// (`RF-02-84`). O navegador declara o `Content-Type` com o `boundary`
// sozinho; declará-lo aqui quebraria o envio.
export async function chamarNucleo<T>(
  caminho: string,
  opcoes: OpcoesDeChamada = {},
): Promise<T> {
  const { chaveDeAplicacao, urlDoNucleo } = obterConfiguracao();

  const cabecalhos: Record<string, string> = {
    [NOME_DO_CABECALHO_DA_CHAVE]: chaveDeAplicacao,
  };
  if (opcoes.token) {
    cabecalhos[NOME_DO_CABECALHO_DE_SESSAO] = `Bearer ${opcoes.token}`;
  }
  if (opcoes.corpo !== undefined) {
    cabecalhos["Content-Type"] = "application/json";
  }

  const resposta = await fetch(`${urlDoNucleo}${caminho}`, {
    method: opcoes.metodo ?? "GET",
    headers: cabecalhos,
    body:
      opcoes.formulario ??
      (opcoes.corpo !== undefined ? JSON.stringify(opcoes.corpo) : undefined),
  });

  if (resposta.status === 204) {
    return undefined as T;
  }

  const corpo = (await resposta.json().catch(() => null)) as CorpoDeErro | T | null;

  if (!resposta.ok) {
    const corpoDeErro: CorpoDeErro = corpo
      ? (corpo as CorpoDeErro)
      : { codigo: "erro_de_rede", mensagem: "Não foi possível falar com o núcleo." };
    const cabecalhoDeEspera = resposta.headers.get("Retry-After");
    const tempoDeEsperaEmSegundos = cabecalhoDeEspera ? Number(cabecalhoDeEspera) : undefined;
    throw new ErroDaApi(resposta.status, corpoDeErro, tempoDeEsperaEmSegundos);
  }

  return corpo as T;
}

/** Lê bytes de uma rota do núcleo — a imagem da pergunta do quiz é a
 * primeira (`RF-09-119`). `chamarNucleo` não serve aqui: ele lê o corpo
 * como JSON. Os dois cabeçalhos continuam obrigatórios, e é por isso que a
 * tela precisa buscar o arquivo em vez de apontar `<img src>` direto para a
 * rota — `<img>` não manda cabeçalho (design — decisão 6). */
export async function lerArquivoDoNucleo(
  caminho: string,
  opcoes: { token?: string | null } = {},
): Promise<Blob> {
  const { chaveDeAplicacao, urlDoNucleo } = obterConfiguracao();

  const cabecalhos: Record<string, string> = {
    [NOME_DO_CABECALHO_DA_CHAVE]: chaveDeAplicacao,
  };
  if (opcoes.token) {
    cabecalhos[NOME_DO_CABECALHO_DE_SESSAO] = `Bearer ${opcoes.token}`;
  }

  const resposta = await fetch(`${urlDoNucleo}${caminho}`, { headers: cabecalhos });

  if (!resposta.ok) {
    const corpo = (await resposta.json().catch(() => null)) as CorpoDeErro | null;
    throw new ErroDaApi(
      resposta.status,
      corpo ?? { codigo: "erro_de_rede", mensagem: "Não foi possível falar com o núcleo." },
    );
  }

  return await resposta.blob();
}

/** O corpo único do PRD-01 quando a resposta do envio o traz. O
 * armazenamento de produção é de terceiro e responde no formato dele, que
 * não é este: aí não há corpo a preservar, e quem chama recebe a recusa com
 * o status e a mensagem de reserva (`RF-01-02`). */
function corpoDeErroDaResposta(requisicao: XMLHttpRequest): CorpoDeErro | null {
  try {
    const corpo = JSON.parse(requisicao.responseText) as Partial<CorpoDeErro>;
    if (typeof corpo?.codigo !== "string" || typeof corpo?.mensagem !== "string") return null;
    return corpo as CorpoDeErro;
  } catch {
    return null;
  }
}

export interface ResultadoDoEnvioDeParte {
  concluido: boolean;
  /** Bytes que o armazenamento confirma ter recebido até agora — é daqui
   * que a retomada depois de queda de rede sabe de onde continuar
   * (`RF-09-19`). */
  bytesRecebidos: number;
}

// Envia uma parte do arquivo pelo protocolo `Content-Range` da sessão
// retomável (`abrir_envio`). O endereço da sessão pode ser relativo — a
// rota local do núcleo, fora de produção — ou absoluto — o Cloud Storage
// em produção, que é credencial própria e não recebe a chave do projeto
// (design — Risks). Usa `XMLHttpRequest`, não `fetch`, porque só ele
// expõe o progresso do envio.
export function enviarParteComProgresso(
  enderecoDaSessao: string,
  parte: Blob,
  contentRange: string,
  aoProgredir: (bytesEnviados: number) => void,
): Promise<ResultadoDoEnvioDeParte> {
  const { chaveDeAplicacao, urlDoNucleo } = obterConfiguracao();
  const relativo = !enderecoDaSessao.startsWith("http");
  const url = relativo ? `${urlDoNucleo}${enderecoDaSessao}` : enderecoDaSessao;

  return new Promise((resolve, reject) => {
    const requisicao = new XMLHttpRequest();
    requisicao.open("PUT", url);
    requisicao.setRequestHeader("Content-Range", contentRange);
    if (relativo) {
      requisicao.setRequestHeader(NOME_DO_CABECALHO_DA_CHAVE, chaveDeAplicacao);
    }
    requisicao.upload.onprogress = (evento) => {
      if (evento.lengthComputable) aoProgredir(evento.loaded);
    };
    requisicao.onload = () => {
      if (requisicao.status === 200 || requisicao.status === 201) {
        // Concluída, a sessão tem o arquivo inteiro: a posição é o total
        // declarado no `Content-Range`, não o tamanho desta parte. Uma
        // sessão já concluída responde 200 a qualquer `PUT`, a sondagem
        // `bytes */total` inclusive (`RF-09-19`).
        resolve({ concluido: true, bytesRecebidos: totalDoContentRange(contentRange) });
        return;
      }
      if (requisicao.status === 308) {
        const faixa = requisicao.getResponseHeader("Range");
        const bytesRecebidos = faixa ? Number(faixa.split("-")[1]) + 1 : 0;
        resolve({ concluido: false, bytesRecebidos });
        return;
      }
      // A recusa do envio chega a quem consome como qualquer outra da
      // camada: substituí-la por texto próprio é o que fazia a tela dizer
      // "tente de novo" quando o núcleo já tinha explicado o motivo
      // (`RF-01-02`, change `cors-do-bucket-de-armazenamento` — decisão 5).
      reject(
        new ErroDaApi(
          requisicao.status,
          corpoDeErroDaResposta(requisicao) ?? {
            codigo: "erro_de_rede",
            mensagem: "Não foi possível enviar o arquivo.",
          },
        ),
      );
    };
    // Sem resposta não há recusa: o navegador barrou, a rede caiu ou a
    // sessão não foi alcançada. Dizer que o núcleo recusou seria inventar
    // uma recusa que ele não deu.
    requisicao.onerror = () => reject(new Error("Não foi possível enviar o arquivo."));
    requisicao.send(parte);
  });
}

function totalDoContentRange(contentRange: string): number {
  return Number(contentRange.slice(contentRange.lastIndexOf("/") + 1));
}

/** O tamanho de cada parte do envio retomável — múltiplo de 256 KiB, como o
 * Cloud Storage exige de toda parte que não seja a última. */
export const TAMANHO_DA_PARTE_DO_ENVIO = 5 * 1024 * 1024;

// O único laço de envio em partes das aplicações. Avança pela posição que o
// armazenamento confirma e encerra na confirmação do arquivo inteiro: depois
// dela, nenhuma parte sai — era a cópia deste laço que, sem olhar
// `concluido`, reenviava partes sem fim a uma sessão já concluída
// (`RF-09-19`, `RF-09-149`, `RF-05-40`, `RF-05-91`). O progresso informado
// nunca recua.
export async function enviarArquivoEmPartes(
  enderecoDaSessao: string,
  arquivo: Blob,
  aoProgredir: (bytesEnviados: number, total: number) => void,
  posicaoInicial = 0,
): Promise<void> {
  const total = arquivo.size;
  let posicao = posicaoInicial;
  let informado = posicaoInicial;
  const informar = (bytes: number) => {
    informado = Math.max(informado, Math.min(bytes, total));
    aoProgredir(informado, total);
  };
  while (posicao < total) {
    const inicio = posicao;
    const fim = Math.min(inicio + TAMANHO_DA_PARTE_DO_ENVIO, total);
    const resultado = await enviarParteComProgresso(
      enderecoDaSessao,
      arquivo.slice(inicio, fim),
      `bytes ${inicio}-${fim - 1}/${total}`,
      (bytesDaParte) => informar(inicio + bytesDaParte),
    );
    if (resultado.concluido) {
      informar(total);
      return;
    }
    posicao = resultado.bytesRecebidos;
    informar(posicao);
  }
}
