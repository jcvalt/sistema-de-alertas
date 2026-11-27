import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router, RouterModule } from '@angular/router';
import { ServicoAutenticacao } from '../../nucleo/servicos/autenticacao.service';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  template: `
    <div class="stage" style="min-height: 80vh; align-items: center; padding: 20px 0;">
      <div class="card" style="max-width: 440px; width: 100%; margin: auto; padding: 26px;">
        <h2>
          <i class="fa-solid fa-arrow-right-to-bracket" style="color: var(--ac); margin-right: 6px;"></i>
          Acesso ao Sistema
        </h2>
        <span class="sm">Sistema Integrado de Alerta e Prevenção de Desastres</span>

        <div *ngIf="mensagemErro" class="card al" style="margin-top: 14px;">
          <h3><i class="fa-solid fa-triangle-exclamation"></i> Atenção</h3>
          <span class="sm">{{ mensagemErro }}</span>
        </div>

        <form (ngSubmit)="entrar()" style="margin-top: 16px;">
          <label><i class="fa-solid fa-id-card"></i> CPF ou E-mail Institucional</label>
          <input
            type="text"
            [(ngModel)]="identificador"
            name="identificador"
            placeholder="Digite seu CPF ou E-mail"
            required>

          <label><i class="fa-solid fa-lock"></i> Senha de Acesso</label>
          <input
            type="password"
            [(ngModel)]="senha"
            name="senha"
            placeholder="Digite sua senha"
            required>

          <button
            type="submit"
            class="btn"
            [disabled]="carregando"
            style="margin-top: 16px;">
            <i class="fa-solid fa-right-to-bracket"></i>
            {{ carregando ? 'Autenticando...' : 'Entrar no Sistema' }}
          </button>
        </form>

        <div style="margin-top: 18px; text-align: center;">
          <span class="sm">Ainda não possui conta no sistema?</span>
          <div style="display: flex; gap: 8px; justify-content: center; margin-top: 8px;">
            <a routerLink="/cadastro" class="btn s" style="color: var(--ac); font-weight: 600; text-decoration: none;">
              <i class="fa-solid fa-user-plus"></i> Novo Cidadão
            </a>
            <a routerLink="/cadastro-servidor" class="btn s" style="color: var(--ac); font-weight: 600; text-decoration: none;">
              <i class="fa-solid fa-user-shield"></i> Novo Servidor
            </a>
          </div>
        </div>

        <div style="margin-top: 22px; border-top: 1px solid var(--ln); padding-top: 14px;">
          <span class="sm" style="display: block; margin-bottom: 8px; font-weight: 600;">
            <i class="fa-solid fa-bolt" style="color: var(--wn);"></i> Acesso Rápido de Demonstração:
          </span>
          <div style="display: flex; flex-direction: column; gap: 6px;">
            <button
              type="button"
              class="btn s"
              style="width: 100%; text-align: left;"
              (click)="preencherDemo('123.456.789-00', 'Senha@123')">
              <i class="fa-solid fa-user"></i> Moradora: Maria da Silva
            </button>
            <button
              type="button"
              class="btn s"
              style="width: 100%; text-align: left;"
              (click)="preencherDemo('111.111.111-11', 'Senha@123')">
              <i class="fa-solid fa-user-shield"></i> Servidor: Defesa Civil de Maceió (2FA)
            </button>
            <button
              type="button"
              class="btn s"
              style="width: 100%; text-align: left;"
              (click)="preencherDemo('000.000.000-00', 'Senha@123')">
              <i class="fa-solid fa-gear"></i> Administrador Geral
            </button>
          </div>
        </div>
      </div>
    </div>
  `,
  styles: []
})
export class ComponenteLogin {
  identificador: string = '123.456.789-00';
  senha: string = 'Senha@123';
  carregando: boolean = false;
  mensagemErro: string = '';

  constructor(
    private servicoAuth: ServicoAutenticacao,
    private router: Router
  ) {}

  preencherDemo(id: string, s: string): void {
    this.identificador = id;
    this.senha = s;
    this.mensagemErro = '';
  }

  entrar(): void {
    if (!this.identificador || !this.senha) {
      this.mensagemErro = 'Preencha o identificador (CPF/E-mail) e a senha.';
      return;
    }

    this.carregando = true;
    this.mensagemErro = '';

    this.servicoAuth.login(this.identificador, this.senha).subscribe({
      next: (resposta) => {
        this.carregando = false;
        if (resposta.requer_segundo_fator) {
          this.router.navigate(['/segundo-fator'], {
            queryParams: { token: resposta.token_temporario }
          });
          return;
        }

        const perfil = resposta.usuario?.perfil;
        if (perfil === 'orgao_responsavel' || perfil === 'administrador') {
          this.router.navigate(['/painel/alerta']);
        } else {
          this.router.navigate(['/morador/inicio']);
        }
      },
      error: (erro) => {
        this.carregando = false;
        this.mensagemErro = erro?.error?.mensagem || 'Identificador ou senha incorretos.';
      }
    });
  }
}
