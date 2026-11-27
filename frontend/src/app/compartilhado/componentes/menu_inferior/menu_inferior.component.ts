import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule, Router } from '@angular/router';

@Component({
  selector: 'app-menu-inferior',
  standalone: true,
  imports: [CommonModule, RouterModule],
  template: `
    <div class="nav">
      <button
        *ngFor="let item of itens"
        [class.on]="router.url.includes(item.rota)"
        (click)="router.navigate([item.rota])">
        <span style="font-size: 17px; margin-bottom: 2px;"><i [class]="item.icone"></i></span>
        {{ item.rotulo }}
      </button>
    </div>
  `,
  styles: []
})
export class ComponenteMenuInferior {
  itens = [
    { rota: '/morador/inicio', icone: 'fa-solid fa-house', rotulo: 'Início' },
    { rota: '/morador/ocorrencia', icone: 'fa-solid fa-bullhorn', rotulo: 'Ocorrência' },
    { rota: '/morador/acoes', icone: 'fa-solid fa-trowel-bricks', rotulo: 'Ações' },
    { rota: '/morador/prevencao', icone: 'fa-solid fa-shield-heart', rotulo: 'Prevenção' },
    { rota: '/morador/cadastro', icone: 'fa-solid fa-id-badge', rotulo: 'Meu Cadastro' },
  ];

  constructor(public router: Router) {}
}
