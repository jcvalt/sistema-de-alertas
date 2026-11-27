export type NivelAlerta = 'Atenção' | 'Alerta' | 'Emergência';
export type GravidadeAlerta = 'Baixa' | 'Média' | 'Alta';
export type SituacaoAlerta = 'Ativo' | 'Encerrado';

export interface Alerta {
  id: number;
  nivel: NivelAlerta;
  gravidade: GravidadeAlerta;
  area_risco: number;
  area_nome?: string;
  localizacao_especifica?: string;
  descricao_orientacoes: string;
  data_hora_emissao?: string;
  hora_formatada?: string;
  autor?: number;
  autor_nome?: string;
  orgao_nome?: string;
  situacao: SituacaoAlerta;
  data_hora_encerramento?: string | null;
  total_moradores_notificados: number;
}

export interface RespostaAlertaAtivo {
  ativo: boolean;
  alerta: Alerta | null;
  area_morador?: string;
}
