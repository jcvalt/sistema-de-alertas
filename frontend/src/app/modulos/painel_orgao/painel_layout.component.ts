import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterOutlet } from '@angular/router';
import { ComponenteMenuLateral } from '../../compartilhado/componentes/menu_lateral/menu_lateral.component';

@Component({
  selector: 'app-painel-layout',
  standalone: true,
  imports: [CommonModule, RouterOutlet, ComponenteMenuLateral],
  template: `
    <div class="stage">
      <div class="panel">
        <app-menu-lateral></app-menu-lateral>
        <div class="main">
          <router-outlet></router-outlet>
        </div>
      </div>
    </div>
  `,
  styles: []
})
export class ComponentePainelLayout {}
