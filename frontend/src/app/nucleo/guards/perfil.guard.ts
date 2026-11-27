import { CanActivateFn, Router } from '@angular/router';
import { inject } from '@angular/core';
import { ServicoAutenticacao } from '../servicos/autenticacao.service';

export const guardaPerfil: CanActivateFn = (route, state) => {
  const servicoAuth = inject(ServicoAutenticacao);
  const router = inject(Router);
  const perfisPermitidos = route.data?.['perfis'] as string[] | undefined;

  const usuario = servicoAuth.usuarioLogado;
  if (!usuario) {
    router.navigate(['/login']);
    return false;
  }

  if (!perfisPermitidos || perfisPermitidos.includes(usuario.perfil)) {
    return true;
  }

  // Redireciona conforme perfil
  if (usuario.perfil === 'morador') {
    router.navigate(['/morador/inicio']);
  } else {
    router.navigate(['/painel/alerta']);
  }
  return false;
};
