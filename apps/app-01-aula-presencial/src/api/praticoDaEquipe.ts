import { chamarNucleo } from "comum/api";

export interface EntregaDoPraticoDaEquipe {
  comprovacao?: string | null;
  entrega_presencial?: boolean;
}

export interface PraticoDaEquipeDeclarado {
  aguardando_mestre: boolean;
  integrantes_declarados: number;
}

// A equipe da aula entrega **uma vez** a comprovação do prático em equipe,
// pelo aparelho dela, e a declaração vale para cada integrante presente
// (`RF-04-85`, `RN-04-43`). A mídia sobe depois, pelo mesmo envio retomável
// do desafio (`comum/trilha/api`), e se propaga a todos na confirmação.
export function entregarPraticoDaEquipe(
  equipeId: string,
  missaoId: string,
  entrega: EntregaDoPraticoDaEquipe,
  token: string,
): Promise<PraticoDaEquipeDeclarado> {
  return chamarNucleo<PraticoDaEquipeDeclarado>(
    `/v1/equipes/${equipeId}/missoes/${missaoId}/desbloqueio`,
    { metodo: "POST", corpo: entrega, token },
  );
}
