import {
  Aviso,
  Botao,
  Cabecalho,
  EstadoDaLista,
  MidiaDoNucleo,
  Moldura,
  SequenciaPaginada,
} from "comum/react";
import { lerArquivoDoConteudo } from "comum/trilha/api";
import { useCallback, useEffect, useRef, useState } from "react";
import {
  declararEscolhaDaEquipe,
  type ItemDaProgramacao,
  obterProgramacaoDoEncontro,
} from "../api/programacao";
import { EntregaDaProducao } from "./EntregaDaProducao";
import { EntregaDoPraticoDaEquipe } from "./EntregaDoPraticoDaEquipe";
import { EquipeDaTrilha } from "./EquipeDaTrilha";
import { TelaDoAssistente } from "./TelaDoAssistente";

interface Props {
  equipeId: string;
  token: string;
  aoVoltar: () => void;
  /** Presente só quando quem está na sessão de trabalho do aparelho é o
   * Mestre — autoriza a homologação da equipe da trilha ali mesmo
   * (`RF-04-62`, `RN-04-18`). */
  podeHomologarEquipeDaTrilha?: boolean;
  tokenDeTrabalho?: string | null;
}

const MENSAGEM_SEM_PROGRAMACAO =
  "Este encontro ainda não tem atividade declarada. Peça a um Mestre para verificar.";

const MENSAGEM_SEM_REDE =
  "Não foi possível atualizar a programação agora. O que já foi carregado continua aqui.";

const MENSAGEM_ESCOLHA_INDISPONIVEL =
  "A escolha está indisponível sem rede. Assim que a rede voltar, você pode escolher.";

// O caminho das trilhas da tela inicial: da equipe escolhida à programação
// do encontro — missão, conteúdo e atividade do dia (`RF-04-35`). A
// programação é lista e a equipe é quem escolhe em qual trabalhar,
// declarando a escolha ao núcleo — a aplicação nunca decide por conta
// própria quando há mais de uma atividade (`RF-02-42`, `RF-04-58`,
// documento 05 §4, documento 02 §5).
export function TelaDaProgramacao({
  equipeId,
  token,
  aoVoltar,
  podeHomologarEquipeDaTrilha = false,
  tokenDeTrabalho = null,
}: Props) {
  const [itens, definirItens] = useState<ItemDaProgramacao[] | null>(null);
  const [semRede, definirSemRede] = useState(false);
  const [idExibido, definirIdExibido] = useState<string | null>(null);
  const [declarando, definirDeclarando] = useState(false);
  const [mostrarAssistente, definirMostrarAssistente] = useState(false);
  // Avançar fica travado enquanto a mídia da vez é buscada, e cede na falha
  // — o mesmo padrão da missão do Guerreiro(a) (`comum/trilha/Missao.tsx`).
  const [midiaCarregando, definirMidiaCarregando] = useState(false);
  const declaradaSozinhaRef = useRef<string | null>(null);

  const carregar = useCallback(async () => {
    try {
      const proximos = await obterProgramacaoDoEncontro(equipeId, token);
      definirItens(proximos);
      definirSemRede(false);
      const corrente = proximos.find((item) => item.corrente);
      definirIdExibido((atual) => {
        if (atual && proximos.some((item) => item.atividade.id === atual)) return atual;
        if (corrente) return corrente.atividade.id;
        if (proximos.length === 1) return proximos[0].atividade.id;
        return null;
      });
    } catch {
      // O conteúdo já carregado permanece na tela — a leitura é dado, não
      // fato a sincronizar, e nunca vai para fila de reenvio (`RF-04-58`).
      definirSemRede(true);
    }
  }, [equipeId, token]);

  useEffect(() => {
    carregar();
  }, [carregar]);

  const declarar = useCallback(
    async (atividadeId: string) => {
      if (semRede) return;
      definirDeclarando(true);
      try {
        await declararEscolhaDaEquipe(equipeId, atividadeId, token);
        definirItens((atual) =>
          atual
            ? atual.map((item) => ({ ...item, corrente: item.atividade.id === atividadeId }))
            : atual,
        );
        definirIdExibido(atividadeId);
      } catch {
        definirSemRede(true);
      } finally {
        definirDeclarando(false);
      }
    },
    [equipeId, token, semRede],
  );

  // Uma única atividade não é escolha: nada a decidir por conta própria, e
  // sem a declaração o campo do painel do dia nasceria sempre vazio.
  useEffect(() => {
    if (itens?.length !== 1 || semRede) return;
    const unica = itens[0];
    if (unica.corrente || declaradaSozinhaRef.current === unica.atividade.id) return;
    declaradaSozinhaRef.current = unica.atividade.id;
    declarar(unica.atividade.id);
  }, [itens, semRede, declarar]);

  if (itens === null && !semRede) {
    return (
      <Moldura>
        <Cabecalho
          titulo="Programação do encontro"
          acao={{ rotulo: "Voltar", aoAcionar: aoVoltar }}
        />
        <EstadoDaLista>Carregando a programação…</EstadoDaLista>
      </Moldura>
    );
  }

  if (mostrarAssistente) {
    return (
      <TelaDoAssistente
        equipeId={equipeId}
        token={token}
        aoVoltar={() => definirMostrarAssistente(false)}
      />
    );
  }

  const item = itens?.find((candidato) => candidato.atividade.id === idExibido) ?? null;

  return (
    <Moldura>
      <Cabecalho
        titulo="Programação do encontro"
        acao={{ rotulo: "Voltar", aoAcionar: aoVoltar }}
      />
      <Botao variante="secundaria" onClick={carregar}>
        Atualizar
      </Botao>
      {semRede && <Aviso tipo="atencao">{MENSAGEM_SEM_REDE}</Aviso>}

      {itens !== null && itens.length === 0 && (
        <Aviso tipo="atencao">{MENSAGEM_SEM_PROGRAMACAO}</Aviso>
      )}

      {itens !== null && itens.length > 1 && (
        <nav aria-label="Atividades do encontro">
          <ul className="cg-escolha-de-atividade">
            {itens.map((candidato) => (
              <li key={candidato.atividade.id}>
                <Botao
                  variante={candidato.corrente ? "primaria" : "secundaria"}
                  onClick={() => declarar(candidato.atividade.id)}
                  desabilitado={declarando || semRede}
                >
                  {candidato.missao_titulo} — {candidato.atividade.titulo}
                </Botao>
              </li>
            ))}
          </ul>
          {semRede && <Aviso tipo="atencao">{MENSAGEM_ESCOLHA_INDISPONIVEL}</Aviso>}
        </nav>
      )}

      {item && (
        <section aria-label="Missão do dia">
          <h2>{item.missao_titulo}</h2>

          {/* Os materiais da aula, só para ler: nada se grava nem se envia
           * (`RF-04-79`). Missão sem materiais não mostra o rótulo. */}
          {item.missao_materiais?.length > 0 && (
            <>
              <h3>Materiais para a aula</h3>
              <ul aria-label="Materiais para a aula">
                {item.missao_materiais.map((material, indice) => (
                  // biome-ignore lint/suspicious/noArrayIndexKey: nomes podem se repetir
                  <li key={`${indice}-${material}`}>{material}</li>
                ))}
              </ul>
            </>
          )}

          <h3>Conteúdo</h3>
          {/* Um conteúdo por vez: a equipe de crianças lê o que está à
           * frente, não a pilha inteira (`RF-04-35`, documento 15 §6.4). A
           * fonte do conteúdo de terceiro acompanha o conteúdo a que
           * pertence — é atribuição de autoria alheia, nunca recolhida. */}
          <SequenciaPaginada
            key={item.atividade.id}
            itens={item.conteudos}
            rotuloDeAvancar="Próximo conteúdo"
            controlesTravados={midiaCarregando}
          >
            {(conteudo) => (
              <div className="cg-conteudo-da-missao">
                {conteudo.tipo === "texto" && <p>{conteudo.corpo}</p>}
                {conteudo.tipo === "link_externo" && (
                  <a href={conteudo.endereco ?? "#"} target="_blank" rel="noreferrer">
                    {conteudo.endereco}
                  </a>
                )}
                {/* Imagem e vídeo vêm em bytes do núcleo, na moldura fixa:
                 * `conteudo.referencia` é a chave do armazenamento, e `<img
                 * src>` não manda a chave da aplicação que toda rota sob
                 * `/v1` exige. A imagem abre em tela cheia ao toque
                 * (`RF-04-35`, decisão do fundador de 2026-11-11). */}
                {(conteudo.tipo === "imagem" || conteudo.tipo === "video") &&
                  conteudo.referencia && (
                    <MidiaDoNucleo
                      id={conteudo.id}
                      buscar={lerArquivoDoConteudo}
                      token={token}
                      tipo={conteudo.tipo}
                      alt={
                        conteudo.tipo === "imagem"
                          ? `Conteúdo de ${item.missao_titulo}`
                          : `Vídeo de ${item.missao_titulo}`
                      }
                      textoDeErro="Esse arquivo não abriu agora. Tente de novo em instantes."
                      aoMudarCarregamento={definirMidiaCarregando}
                      ampliavel
                    />
                  )}
                {conteudo.tipo === "arquivo" && conteudo.referencia && (
                  <a href={conteudo.referencia}>Arquivo de apoio</a>
                )}
                {conteudo.autoria === "terceiro" && conteudo.fonte && (
                  <p className="cg-fonte-do-conteudo">Fonte: {conteudo.fonte}</p>
                )}
              </div>
            )}
          </SequenciaPaginada>

          <h3>Atividade do dia</h3>
          <p>{item.atividade.titulo}</p>
          {item.atividade.descricao && <p>{item.atividade.descricao}</p>}
          <p>{item.atividade.producao_esperada}</p>

          <Botao variante="secundaria" onClick={() => definirMostrarAssistente(true)}>
            Perguntar ao assistente de trilhas
          </Botao>

          {item.bibliografia.length > 0 && (
            <>
              <h3>Bibliografia</h3>
              <ul aria-label="Bibliografia da missão">
                {item.bibliografia.map((entrada) => (
                  <li key={entrada.id}>
                    {entrada.titulo} — {entrada.capitulo}
                    {entrada.apoiador_nome && <> · doado por {entrada.apoiador_nome}</>}
                  </li>
                ))}
              </ul>
            </>
          )}

          <EquipeDaTrilha
            trilhaId={item.trilha_id}
            trilhaTitulo={item.trilha_titulo}
            tokenDoGuerreiro={token}
            podeHomologar={podeHomologarEquipeDaTrilha}
            tokenDeTrabalho={tokenDeTrabalho}
          />

          {item.pratico_da_equipe ? (
            <EntregaDoPraticoDaEquipe
              equipeId={equipeId}
              missaoId={item.missao_id}
              token={token}
              pratico={item.pratico_da_equipe}
            />
          ) : (
            <EntregaDaProducao
              equipeId={equipeId}
              token={token}
              producaoEsperada={item.atividade.producao_esperada}
            />
          )}
        </section>
      )}
    </Moldura>
  );
}
