export type CategoriaPrevencao =
  | 'Antes: prepare-se'
  | 'Durante: o que fazer'
  | 'Depois: retorno';

export interface OrientacaoPrevencao {
  id: number;
  titulo: string;
  conteudo: string;
  categoria: CategoriaPrevencao;
  area_risco?: number | null;
  nome_area?: string;
  ordem_exibicao: number;
  publicado_por?: number;
  nome_publicador?: string;
  criado_em?: string;
}
