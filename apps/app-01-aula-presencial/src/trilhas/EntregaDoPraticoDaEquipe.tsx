import { ErroDaApi } from "comum/api";
import { Aviso, Botao } from "comum/react";
import {
  abrirEnvioDaComprovacao,
  confirmarEnvioDaComprovacao,
  enviarComprovacao,
  FORMAS_DE_COMPROVACAO_EM_TEXTO,
  type FormaDeComprovacao,
} from "comum/trilha/api";
import { useId, useState } from "react";
import { entregarPraticoDaEquipe } from "../api/praticoDaEquipe";
import type { PraticoDaEquipe } from "../api/programacao";

interface Props {
  equipeId: string;
  missaoId: string;
  token: string;
  pratico: PraticoDaEquipe;
}

const ROTULO_DA_FORMA: Record<FormaDeComprovacao, string> = {
  texto: "um texto",
  imagem: "uma foto ou imagem",
  audio: "um áudio",
  video: "um vídeo",
  arquivo: "um arquivo",
  link_externo: "um link",
};

// O desafio prático em equipe é entregue **uma vez**, pelo aparelho da
// equipe da aula, e vale para cada integrante presente: o Mestre julga num
// ato só (`RF-04-85`, `RN-04-43`, `RF-09-156`). A mídia sobe depois da
// declaração, pelo mesmo envio retomável do desafio. A entrega presencial é
// a alternativa de quem mostra a produção ao Mestre no encontro.
export function EntregaDoPraticoDaEquipe({ equipeId, missaoId, token, pratico }: Props) {
  const forma = pratico.forma_de_comprovacao;
  const emTexto = forma === null || FORMAS_DE_COMPROVACAO_EM_TEXTO.includes(forma);
  const [texto, definirTexto] = useState("");
  const [arquivo, definirArquivo] = useState<File | null>(null);
  const [enviando, definirEnviando] = useState(false);
  const [erro, definirErro] = useState<string | null>(null);
  const [entregues, definirEntregues] = useState<number | null>(null);
  const idDoCampo = useId();

  async function entregar(presencial: boolean) {
    definirErro(null);
    definirEnviando(true);
    try {
      const declarado = await entregarPraticoDaEquipe(
        equipeId,
        missaoId,
        presencial
          ? { entrega_presencial: true }
          : { comprovacao: emTexto && forma !== null ? texto : null },
        token,
      );
      if (!presencial && !emTexto && arquivo !== null) {
        const endereco = await abrirEnvioDaComprovacao(
          missaoId,
          arquivo.type,
          arquivo.size,
          token,
        );
        await enviarComprovacao(endereco, arquivo, () => {});
        await confirmarEnvioDaComprovacao(missaoId, token);
      }
      definirEntregues(declarado.integrantes_declarados);
    } catch (erroCapturado) {
      definirErro(
        erroCapturado instanceof ErroDaApi
          ? erroCapturado.message
          : "Não foi possível entregar agora. Tente de novo em instantes.",
      );
    } finally {
      definirEnviando(false);
    }
  }

  if (entregues !== null) {
    return (
      <Aviso tipo="sucesso">
        Entregue pela equipe! Vale para {entregues} integrante(s) presente(s). Agora é só
        esperar o Mestre conferir.
      </Aviso>
    );
  }

  const faltaOQueEntregar =
    forma !== null && (emTexto ? texto.trim() === "" : arquivo === null);

  return (
    <section aria-label="Desafio prático da equipe" className="cg-pratico-da-equipe">
      <h3>Desafio prático da equipe</h3>
      <p>
        Esta atividade é o desafio que abre a próxima missão. A equipe entrega uma vez, e vale
        para cada integrante presente.
      </p>
      {forma !== null && <p>Para cumprir, entreguem {ROTULO_DA_FORMA[forma]}.</p>}
      {pratico.criterio_de_aceite && (
        <p>
          <strong>O que o Mestre vai conferir:</strong> {pratico.criterio_de_aceite}
        </p>
      )}
      {erro && <Aviso tipo="erro">{erro}</Aviso>}

      {forma !== null && emTexto && (
        <div className="cg-campo">
          <label htmlFor={idDoCampo}>
            {forma === "link_externo" ? "Link da produção" : "Texto da produção"}
          </label>
          <textarea
            id={idDoCampo}
            value={texto}
            onChange={(evento) => definirTexto(evento.target.value)}
          />
        </div>
      )}
      {forma !== null && !emTexto && (
        <div className="cg-campo">
          <label htmlFor={idDoCampo}>Arquivo da produção</label>
          <input
            id={idDoCampo}
            type="file"
            onChange={(evento) => definirArquivo(evento.target.files?.[0] ?? null)}
          />
        </div>
      )}

      <Botao onClick={() => entregar(false)} desabilitado={enviando || faltaOQueEntregar}>
        {enviando ? "Entregando…" : "Entregar pela equipe"}
      </Botao>
      <Botao variante="secundaria" onClick={() => entregar(true)} desabilitado={enviando}>
        Vamos mostrar ao Mestre no encontro
      </Botao>
    </section>
  );
}
