export interface Morador {
  id: number;
  usuario: number;
  cpf: string;
  nome_completo: string;
  celular: string;
  cep: string;
  logradouro: string;
  numero: string;
  bairro: string;
  municipio: string;
  estado: string;
  complemento?: string | null;
  endereco_completo?: string;
  area_risco: number;
  nome_area_risco?: string;
  quantidade_pessoas_residencia: number;
  relacao_pessoas_residencia?: string | null;
  possui_cadeirante: boolean;
  quantidade_cadeirantes: number;
  possui_necessidade_especial: boolean;
  descricao_necessidade_especial?: string | null;
  data_cadastro?: string;
  data_ultima_atualizacao?: string;
}

export interface MoradorTabelaConsulta {
  id: number;
  nome_completo: string;
  endereco: string;
  pessoas: number;
  cadeirante: string;
  doente_especial: string;
  atualizado: string;
  area_risco_id: number;
}
