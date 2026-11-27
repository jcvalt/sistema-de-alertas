import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Router, RouterModule } from '@angular/router';
import { ServicoAutenticacao } from '../../../nucleo/servicos/autenticacao.service';

@Component({
  selector: 'app-menu-lateral',
  standalone: true,
  imports: [CommonModule, RouterModule],
  template: `
    <div class="side">
      <button
        *ngFor="let item of itens"
        [class.on]="router.url.includes(item.rota)"
        (click)="router.navigate([item.rota])">
        <i [class]="item.icone" style="width: 18px; margin-right: 6px;"></i>
        {{ item.rotulo }}
      </button>
      <button
        *ngIf="usuario?.perfil === 'administrador'"
        [class.on]="router.url.includes('/painel/usuarios')"
        (click)="router.navigate(['/painel/usuarios'])">
        <i class="fa-solid fa-users-gear" style="width: 18px; margin-right: 6px;"></i>
        Usuários
      </button>
    </div>
  `,
  styles: []
})
export class ComponenteMenuLateral {
  itens = [
    { rota: '/painel/alerta', icone: 'fa-solid fa-triangle-exclamation', rotulo: 'Emitir alerta' },
    { rota: '/painel/areas', icone: 'fa-solid fa-map-location-dot', rotulo: 'Áreas de risco' },
    { rota: '/painel/moradores', icone: 'fa-solid fa-users', rotulo: 'Moradores' },
    { rota: '/painel/ocorrencias', icone: 'fa-solid fa-clipboard-list', rotulo: 'Ocorrências' },
    { rota: '/painel/sensores', icone: 'fa-solid fa-tower-broadcast', rotulo: 'Sensores' },
    { rota: '/painel/publicar-acao', icone: 'fa-solid fa-bullhorn', rotulo: 'Publicar Ação' },
    { rota: '/painel/publicar-prevencao', icone: 'fa-solid fa-shield-halved', rotulo: 'Publicar Prevenção' },
  ];

  constructor(
    public router: Router,
    public servicoAuth: ServicoAutenticacao
  ) {}

  get usuario() {
    return this.servicoAuth.usuarioLogado;
  }
}
