export interface SensorMonitoramento {
  id: number;
  identificacao: string;
  tipo_sensor: string;
  area_risco: number;
  nome_area?: string;
  limite_referencia_maximo: number;
  unidade_medida: string;
  situacao: 'Ativo' | 'Inativo';
  criado_em?: string;
}

export interface AvisoSensor {
  id: number;
  sensor: number;
  identificacao_sensor: string;
  tipo_sensor: string;
  nome_area: string;
  leitura: number;
  valor_lido: number;
  limite: number;
  unidade: string;
  data_hora_aviso: string;
  descricao_aviso: string;
  situacao: 'Pendente' | 'Avaliado' | 'Descartado';
  avaliado_por?: number | null;
  data_hora_avaliacao?: string | null;
}
