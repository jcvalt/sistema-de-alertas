import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-etiqueta',
  standalone: true,
  imports: [CommonModule],
  template: `
    <span [class]="classeEtiqueta">
      <ng-content></ng-content>
    </span>
  `,
  styles: []
})
export class ComponenteEtiqueta {
  @Input() cor: 'padrao' | 'verde' | 'vermelho' = 'padrao';

  get classeEtiqueta(): string {
    const cores = {
      padrao: 'tag',
      verde: 'tag g',
      vermelho: 'tag r'
    };
    return cores[this.cor];
  }
}
