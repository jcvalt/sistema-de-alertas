import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { ServicoAutenticacao } from '../../nucleo/servicos/autenticacao.service';

@Component({
  selector: 'app-segundo-fator',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="stage" style="min-height: 80vh; align-items: center;">
      <div class="card" style="max-width: 400px; width: 100%; margin: auto; padding: 24px;">
        <h2>Autenticação em Dois Fatores</h2>
        <span class="sm">Segurança reforçada obrigatória para o Órgão Emissor (RS001)</span>

        <div *ngIf="mensagemErro" class="card al" style="margin-top: 14px;">
          <h3>⚠️ Código Inválido</h3>
          <span class="sm">{{ mensagemErro }}</span>
        </div>

        <div class="card okc sm" style="margin-top: 14px;">
          🔒 Digite o código de 6 dígitos gerado pelo seu aplicativo autenticador (TOTP) ou use o código de homologação abaixo.
        </div>

        <form (ngSubmit)="validar()" style="margin-top: 14px;">
          <label>Código de 6 dígitos</label>
          <input
            type="text"
            [(ngModel)]="codigoTotp"
            name="codigoTotp"
            maxlength="6"
            placeholder="000000"
            style="letter-spacing: 4px; font-size: 20px; text-align: center;"
            required>

          <button
            type="submit"
            class="btn"
            [disabled]="carregando || codigoTotp.length !== 6">
            {{ carregando ? 'Validando...' : 'Confirmar e Acessar' }}
          </button>
        </form>

        <div style="margin-top: 20px; text-align: center;">
          <button type="button" class="btn s" (click)="voltar()">Voltar ao Login</button>
        </div>
      </div>
    </div>
  `,
  styles: []
})
export class ComponenteSegundoFator implements OnInit {
  tokenTemporario: string = '';
  codigoTotp: string = '';
  carregando: boolean = false;
  mensagemErro: string = '';

  constructor(
    private servicoAuth: ServicoAutenticacao,
    private router: Router
  ) {}

  ngOnInit(): void {
    this.tokenTemporario = sessionStorage.getItem('token_temporario_2fa') || '';
    if (!this.tokenTemporario) {
      this.router.navigate(['/login']);
    }
  }

  validar(): void {
    this.carregando = true;
    this.mensagemErro = '';

    this.servicoAuth.validarSegundoFator(this.tokenTemporario, this.codigoTotp).subscribe({
      next: () => {
        this.carregando = false;
        sessionStorage.removeItem('token_temporario_2fa');
        this.router.navigate(['/painel/alerta']);
      },
      error: (erro) => {
        this.carregando = false;
        this.mensagemErro = erro?.error?.mensagem || 'Código de dois fatores inválido. Tente novamente.';
      }
    });
  }

  voltar(): void {
    sessionStorage.removeItem('token_temporario_2fa');
    this.router.navigate(['/login']);
  }
}
