import { ErroDaApi, ehRecusaDeSessao } from "comum/api";
import { useSessao } from "comum/autenticacao";
import { Aviso, Botao } from "comum/react";
import { type FormEvent, useId, useState } from "react";
import { CHAVE_DO_SENSOR, URL_DO_NUCLEO } from "../api/configuracao";
import {
  consultarSeriesDoDesafio,
  emitirCredencialDoSensor,
  type SerieDoDesafio,
} from "./api";
import { montarConfigDoSensor } from "./configDoSensor";

interface Props {
  idDaTrilha: string;
  idDoDesafio: string;
  // A unidade do tipo de coleta do desafio, que vai para o `config.h`.
  unidade: string;
}

const ROTULO_DO_ESTADO: Record<string, string> = {
  ativa: "Ativa",
  interrompida: "Interrompida",
  encerrada: "Encerrada",
};

const IDENTIFICADOR_SUGERIDO = "sensor-01";

// O arquivo da credencial recém-emitida. O segredo existe só aqui, dentro do
// texto do `config.h`, e some quando a entrega fecha (`RN-09-67`).
interface Entrega {
  idDaSerie: string;
  conteudo: string;
}

function baixarArquivo(conteudo: string) {
  const arquivo = new Blob([conteudo], { type: "text/x-c" });
  const endereco = URL.createObjectURL(arquivo);
  const ancora = document.createElement("a");
  ancora.href = endereco;
  ancora.download = "config.h";
  ancora.click();
  URL.revokeObjectURL(endereco);
}

// As séries do desafio de coleta, para o Mestre autor emitir a credencial
// do sensor na série do Guerreiro(a) e entregar o `config.h` preenchido
// (`RF-09-152`, `RF-09-153`, `RF-09-154`).
export function SeriesDoDesafio({ idDaTrilha, idDoDesafio, unidade }: Props) {
  const { sessao, tratarRecusaDeSessao } = useSessao();
  const idDoIdentificador = useId();
  const [series, definirSeries] = useState<SerieDoDesafio[] | null>(null);
  const [carregando, definirCarregando] = useState(false);
  const [serieEmEmissao, definirSerieEmEmissao] = useState<string | null>(null);
  const [identificador, definirIdentificador] = useState(IDENTIFICADOR_SUGERIDO);
  const [enviando, definirEnviando] = useState(false);
  const [entrega, definirEntrega] = useState<Entrega | null>(null);
  const [erro, definirErro] = useState<string | null>(null);

  function tratarErro(erroCapturado: unknown, mensagemPadrao: string) {
    if (ehRecusaDeSessao(erroCapturado)) {
      tratarRecusaDeSessao();
      return;
    }
    definirErro(erroCapturado instanceof ErroDaApi ? erroCapturado.message : mensagemPadrao);
  }

  async function carregar() {
    if (!sessao) return;
    definirErro(null);
    definirCarregando(true);
    try {
      definirSeries(await consultarSeriesDoDesafio(idDoDesafio, sessao.token));
    } catch (erroCapturado) {
      tratarErro(erroCapturado, "Não foi possível carregar as séries. Tente novamente.");
    } finally {
      definirCarregando(false);
    }
  }

  function abrirEmissao(idDaSerie: string) {
    definirErro(null);
    definirIdentificador(IDENTIFICADOR_SUGERIDO);
    definirSerieEmEmissao(idDaSerie);
  }

  async function emitir(evento: FormEvent) {
    evento.preventDefault();
    if (!sessao || !serieEmEmissao) return;
    const identificadorLimpo = identificador.trim();
    if (!identificadorLimpo) {
      definirErro("Informe o identificador do aparelho.");
      return;
    }
    definirErro(null);
    definirEnviando(true);
    try {
      const credencial = await emitirCredencialDoSensor(
        {
          serie_de_coleta_id: serieEmEmissao,
          identificador: identificadorLimpo,
          trilha_id: idDaTrilha,
        },
        sessao.token,
      );
      definirEntrega({
        idDaSerie: serieEmEmissao,
        conteudo: montarConfigDoSensor({
          urlDoNucleo: URL_DO_NUCLEO,
          chaveDoSensor: CHAVE_DO_SENSOR,
          identificador: credencial.identificador,
          segredo: credencial.segredo,
          serieDeColetaId: serieEmEmissao,
          unidade,
        }),
      });
      definirSerieEmEmissao(null);
    } catch (erroCapturado) {
      tratarErro(erroCapturado, "Não foi possível emitir a credencial. Tente novamente.");
    } finally {
      definirEnviando(false);
    }
  }

  function concluirEntrega() {
    if (!entrega) return;
    const idDaSerie = entrega.idDaSerie;
    definirEntrega(null);
    definirSeries((atuais) =>
      (atuais ?? []).map((serie) =>
        serie.id === idDaSerie ? { ...serie, tem_credencial_ativa: true } : serie,
      ),
    );
  }

  if (series === null) {
    return (
      <div>
        {erro && <Aviso tipo="erro">{erro}</Aviso>}
        <Botao variante="secundaria" onClick={carregar} desabilitado={carregando}>
          Ver séries e sensores
        </Botao>
      </div>
    );
  }

  return (
    <section aria-label="Séries do desafio">
      {erro && <Aviso tipo="erro">{erro}</Aviso>}

      {entrega && (
        <div>
          <Aviso tipo="atencao">
            Credencial emitida. Baixe o config.h agora e entregue ao Guerreiro(a): o segredo do
            sensor está só nele e não aparece de novo. Perdido o arquivo, é preciso revogar a
            credencial e emitir outra.
          </Aviso>
          <Botao onClick={() => baixarArquivo(entrega.conteudo)}>Baixar config.h</Botao>
          <Botao variante="secundaria" onClick={concluirEntrega}>
            Concluir
          </Botao>
        </div>
      )}

      {series.length === 0 ? (
        <p>Nenhum Guerreiro(a) abriu série neste desafio ainda.</p>
      ) : (
        <ul>
          {series.map((serie) => (
            <li key={serie.id}>
              {serie.nick_do_coletor} · {serie.rotulo_do_local} ·{" "}
              {ROTULO_DO_ESTADO[serie.estado] ?? serie.estado}
              {serie.tem_credencial_ativa ? (
                <span> · Sensor ativo</span>
              ) : serieEmEmissao === serie.id ? (
                <form onSubmit={emitir}>
                  <div className="cg-campo">
                    <label htmlFor={idDoIdentificador}>Identificador do aparelho</label>
                    <input
                      id={idDoIdentificador}
                      value={identificador}
                      onChange={(evento) => definirIdentificador(evento.target.value)}
                    />
                  </div>
                  <Botao tipo="submit" desabilitado={enviando}>
                    Emitir e gerar config.h
                  </Botao>
                  <Botao variante="secundaria" onClick={() => definirSerieEmEmissao(null)}>
                    Cancelar
                  </Botao>
                </form>
              ) : (
                !entrega && (
                  <Botao variante="secundaria" onClick={() => abrirEmissao(serie.id)}>
                    Emitir credencial do sensor
                  </Botao>
                )
              )}
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
