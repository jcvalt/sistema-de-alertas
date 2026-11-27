import { HttpInterceptorFn } from '@angular/common/http';
import { inject } from '@angular/core';
import { ServicoAutenticacao } from '../servicos/autenticacao.service';

export const interceptorToken: HttpInterceptorFn = (req, next) => {
  const servicoAuth = inject(ServicoAutenticacao);
  const token = servicoAuth.tokenAcesso;

  if (token) {
    const requisicaoClonada = req.clone({
      setHeaders: {
        Authorization: `Bearer ${token}`
      }
    });
    return next(requisicaoClonada);
  }

  return next(req);
};
