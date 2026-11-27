import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Router, RouterModule } from '@angular/router';
import { ServicoAutenticacao } from '../../../nucleo/servicos/autenticacao.service';

@Component({
  selector: 'app-cabecalho',
  standalone: true,
  imports: [CommonModule, RouterModule],
  template: `
    <div class="top">
      <h1>
        <i class="fa-solid fa-triangle-exclamation" style="color: var(--ac); margin-right: 6px;"></i>
        Alerta e Prevenção de Desastres 
        <span class="sm"><i class="fa-solid fa-shield-halved"></i> Oficial Defesa Civil</span>
      </h1>
      
      <div class="seg" *ngIf="servicoAuth.estaAutenticado">
        <button
          [class.on]="estaNaRota('/morador')"
          (click)="navegar('/morador/inicio')">
          <i class="fa-solid fa-mobile-screen"></i> Morador (App)
        </button>
        <button
          *ngIf="usuario?.perfil !== 'morador'"
          [class.on]="estaNaRota('/painel')"
          (click)="navegar('/painel/alerta')">
          <i class="fa-solid fa-desktop"></i> Servidor (Painel)
        </button>
        <button (click)="sair()" title="Encerrar sessão" style="color: var(--dg)">
          <i class="fa-solid fa-arrow-right-from-bracket"></i> Sair
        </button>
      </div>

      <div class="seg" *ngIf="!servicoAuth.estaAutenticado">
        <a routerLink="/introducao" class="on" style="text-decoration:none; display:inline-flex; align-items:center; gap:4px;">
          <i class="fa-solid fa-compass"></i> Introdução
        </a>
        <a routerLink="/login" style="text-decoration:none; display:inline-flex; align-items:center; gap:4px; padding: 9px 12px; color: var(--tx);">
          <i class="fa-solid fa-arrow-right-to-bracket"></i> Entrar
        </a>
      </div>
    </div>
    <div class="note">
      <i class="fa-solid fa-circle-check" style="color: var(--ok);"></i> Sistema oficial de prevenção e gestão de riscos geológicos e hidrológicos.
    </div>
  `,
  styles: []
})
export class ComponenteCabecalho {
  constructor(
    public servicoAuth: ServicoAutenticacao,
    private router: Router
  ) {}

  get usuario() {
    return this.servicoAuth.usuarioLogado;
  }

  estaNaRota(prefixo: string): boolean {
    return this.router.url.startsWith(prefixo);
  }

  navegar(caminho: string): void {
    this.router.navigate([caminho]);
  }

  sair(): void {
    this.servicoAuth.logout();
    this.router.navigate(['/login']);
  }
}
