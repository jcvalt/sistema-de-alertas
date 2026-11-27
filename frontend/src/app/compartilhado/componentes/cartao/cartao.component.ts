import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-cartao',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div [class]="classeCartao">
      <ng-content></ng-content>
    </div>
  `,
  styles: []
})
export class ComponenteCartao {
  @Input() tipo: 'normal' | 'alerta' | 'sucesso' = 'normal';
  @Input() classeExtra: string = '';

  get classeCartao(): string {
    const tipos = {
      normal: 'card',
      alerta: 'card al',
      sucesso: 'card okc'
    };
    return `${tipos[this.tipo]} ${this.classeExtra}`.trim();
  }
}
