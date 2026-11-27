export type TipoRisco = 'Deslizamento' | 'Alagamento';
export type NivelRisco = 'Baixo' | 'Médio' | 'Alto';
export type SituacaoAreaRisco = 'Ativa' | 'Em monitoramento' | 'Desativada';

export interface AreaRisco {
  id: number;
  nome: string;
  bairro: string;
  municipio: string;
  delimitacao_geografica: string;
  tipo_risco: TipoRisco;
  nivel_risco_atual: NivelRisco;
  situacao: SituacaoAreaRisco;
  criado_em?: string;
  atualizado_em?: string;
}
