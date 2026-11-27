export type TipoAcao = 'Ação em andamento' | 'Concluída' | 'Comunicado';

export interface AcaoPublica {
  id: number;
  titulo: string;
  texto: string;
  data_publicacao?: string;
  data_formatada?: string;
  area_risco?: number | null;
  nome_area?: string;
  tipo: TipoAcao;
  publicado_por?: number;
  nome_publicador?: string;
}
