import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterOutlet } from '@angular/router';
import { ComponenteCabecalho } from './compartilhado/componentes/cabecalho/cabecalho.component';

@Component({
  selector: 'app-raiz',
  standalone: true,
  imports: [CommonModule, RouterOutlet, ComponenteCabecalho],
  template: `
    <app-cabecalho></app-cabecalho>
    <router-outlet></router-outlet>
  `,
  styles: []
})
export class AppComponent {}
