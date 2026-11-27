import { CanActivateFn, Router } from '@angular/router';
import { inject } from '@angular/core';
import { ServicoAutenticacao } from '../servicos/autenticacao.service';

export const guardaAutenticacao: CanActivateFn = (route, state) => {
  const servicoAuth = inject(ServicoAutenticacao);
  const router = inject(Router);

  if (servicoAuth.estaAutenticado) {
    return true;
  }

  router.navigate(['/login']);
  return false;
};
