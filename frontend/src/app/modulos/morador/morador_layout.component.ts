import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterOutlet } from '@angular/router';
import { ComponenteMenuInferior } from '../../compartilhado/componentes/menu_inferior/menu_inferior.component';

@Component({
  selector: 'app-morador-layout',
  standalone: true,
  imports: [CommonModule, RouterOutlet, ComponenteMenuInferior],
  template: `
    <div class="stage">
      <div class="phone">
        <div class="screen">
          <router-outlet></router-outlet>
        </div>
        <app-menu-inferior></app-menu-inferior>
      </div>
    </div>
  `,
  styles: []
})
export class ComponenteMoradorLayout {}
