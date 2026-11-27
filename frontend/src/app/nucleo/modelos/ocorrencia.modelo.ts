export type TipoOcorrencia =
  | 'Rachadura em casa'
  | 'Solo cedendo'
  | 'Muro ou barreira danificado'
  | 'Água barrenta em nascente'
  | 'Outro';

export type SituacaoOcorrencia =
  | 'Recebida'
  | 'Em análise'
  | 'Encaminhada'
  | 'Resolvida'
  | 'Improcedente';

export interface Ocorrencia {
  id: number;
  morador?: number;
  morador_nome?: string;
  morador_area?: string;
  tipo: TipoOcorrencia;
  localizacao: string;
  descricao: string;
  foto_url?: string | null;
  data_hora_registro?: string;
  data_formatada?: string;
  situacao: SituacaoOcorrencia;
  parecer_orgao?: string | null;
  atualizado_em?: string;
}
