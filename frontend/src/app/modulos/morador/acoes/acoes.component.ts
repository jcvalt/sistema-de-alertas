import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ServicoAcao } from '../../../nucleo/servicos/acao.service';
import { AcaoPublica } from '../../../nucleo/modelos/acao.modelo';

@Component({
  selector: 'app-acoes-morador',
  standalone: true,
  imports: [CommonModule],
  template: `
    <h2>Ações do órgão público</h2>

    <div *ngIf="acoes.length === 0" class="sm" style="padding: 12px 0;">
      Nenhuma ação ou comunicado publicado até o momento.
    </div>

    <div *ngFor="let a of acoes" class="card">
      <span class="tag" [class.g]="a.tipo === 'Concluída'">
        {{ a.tipo }}
      </span>
      <span class="sm">{{ a.nome_area || 'Todas as áreas' }}</span>
      <h3 style="margin-top: 6px">{{ a.titulo }}</h3>
      <span class="sm">{{ a.texto }}</span>
    </div>
  `,
  styles: []
})
export class ComponenteAcoesMorador implements OnInit {
  acoes: AcaoPublica[] = [];

  constructor(private servicoAcao: ServicoAcao) {}

  ngOnInit(): void {
    this.carregarAcoes();
  }

  carregarAcoes(): void {
    this.servicoAcao.listarTodas().subscribe({
      next: (dados) => {
        this.acoes = dados;
      },
      error: () => {}
    });
  }
}
