import { Component, Input, Output, EventEmitter } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-botao',
  standalone: true,
  imports: [CommonModule],
  template: `
    <button
      [type]="tipoBotao"
      [class]="classeBotao"
      [disabled]="desabilitado"
      (click)="aoClicar.emit($event)">
      <ng-content></ng-content>
    </button>
  `,
  styles: []
})
export class ComponenteBotao {
  @Input() estilo: 'primario' | 'perigo' | 'secundario' = 'primario';
  @Input() tipoBotao: 'button' | 'submit' | 'reset' = 'button';
  @Input() desabilitado: boolean = false;
  @Input() classeExtra: string = '';
  @Output() aoClicar = new EventEmitter<MouseEvent>();

  get classeBotao(): string {
    const estilos = {
      primario: 'btn',
      perigo: 'btn d',
      secundario: 'btn s'
    };
    return `${estilos[this.estilo]} ${this.classeExtra}`.trim();
  }
}
