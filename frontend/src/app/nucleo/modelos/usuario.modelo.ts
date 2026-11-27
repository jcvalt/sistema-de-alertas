export type PerfilUsuario = 'morador' | 'orgao_responsavel' | 'administrador';
export type SituacaoUsuario = 'ativo' | 'inativo';

export interface Usuario {
  id: number;
  nome_completo: string;
  cpf: string;
  email: string;
  celular: string;
  perfil: PerfilUsuario;
  orgao_instituicao?: string | null;
  situacao: SituacaoUsuario;
  segundo_fator_ativo: boolean;
  criado_em?: string;
  atualizado_em?: string;
}

export interface RespostaAutenticacao {
  requer_segundo_fator: boolean;
  token_temporario?: string;
  token_acesso?: string;
  usuario: Partial<Usuario>;
}
