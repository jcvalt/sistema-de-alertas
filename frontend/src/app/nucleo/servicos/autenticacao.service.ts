import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { BehaviorSubject, Observable, tap } from 'rxjs';
import { Usuario, RespostaAutenticacao } from '../modelos/usuario.modelo';
import { ServicoArmazenamentoLocal } from './armazenamento_local.service';

@Injectable({
  providedIn: 'root'
})
export class ServicoAutenticacao {
  private readonly urlBase = '/api/auth';
  private readonly CHAVE_TOKEN = 'token_acesso_alerta';
  private readonly CHAVE_USUARIO = 'usuario_atual_alerta';

  private usuarioAtualSubject = new BehaviorSubject<Usuario | null>(null);
  public usuarioAtual$ = self => this.usuarioAtualSubject.asObservable();

  constructor(
    private http: HttpClient,
    private armazenamento: ServicoArmazenamentoLocal
  ) {
    const usuarioSalvo = this.armazenamento.obterItem<Usuario>(this.CHAVE_USUARIO);
    if (usuarioSalvo) {
      this.usuarioAtualSubject.next(usuarioSalvo);
    }
  }

  public get usuarioLogado(): Usuario | null {
    return this.usuarioAtualSubject.value;
  }

  public get estaAutenticado(): boolean {
    return !!this.armazenamento.obterItem<string>(this.CHAVE_TOKEN);
  }

  public get tokenAcesso(): string | null {
    return this.armazenamento.obterItem<string>(this.CHAVE_TOKEN);
  }

  login(identificador: string, senha: string): Observable<RespostaAutenticacao> {
    return this.http.post<RespostaAutenticacao>(`${this.urlBase}/login/`, { identificador, senha }).pipe(
      tap(resposta => {
        if (!resposta.requer_segundo_fator && resposta.token_acesso && resposta.usuario) {
          this.definirSessao(resposta.token_acesso, resposta.usuario as Usuario);
        }
      })
    );
  }

  cadastrar(dados: any): Observable<any> {
    return this.http.post<any>(`${this.urlBase}/cadastro/`, dados).pipe(
      tap(resposta => {
        if (resposta.token_acesso && resposta.usuario) {
          this.definirSessao(resposta.token_acesso, resposta.usuario as Usuario);
        }
      })
    );
  }

  cadastrarServidor(dados: any): Observable<any> {
    return this.http.post<any>(`${this.urlBase}/cadastro-servidor/`, dados).pipe(
      tap(resposta => {
        if (resposta.token_acesso && resposta.usuario) {
          this.definirSessao(resposta.token_acesso, resposta.usuario as Usuario);
        }
      })
    );
  }

  validarSegundoFator(tokenTemporario: string, codigoTotp: string): Observable<RespostaAutenticacao> {
    return this.http.post<RespostaAutenticacao>(`${this.urlBase}/segundo-fator/`, {
      token_temporario: tokenTemporario,
      codigo_totp: codigoTotp
    }).pipe(
      tap(resposta => {
        if (resposta.token_acesso && resposta.usuario) {
          this.definirSessao(resposta.token_acesso, resposta.usuario as Usuario);
        }
      })
    );
  }

  definirSessao(token: string, usuario: Usuario): void {
    this.armazenamento.salvarItem(this.CHAVE_TOKEN, token);
    this.armazenamento.salvarItem(this.CHAVE_USUARIO, usuario);
    this.usuarioAtualSubject.next(usuario);
  }

  logout(): void {
    this.armazenamento.removerItem(this.CHAVE_TOKEN);
    this.armazenamento.removerItem(this.CHAVE_USUARIO);
    this.usuarioAtualSubject.next(null);
  }
}
