import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ServicoPrevencao } from '../../../nucleo/servicos/prevencao.service';
import { OrientacaoPrevencao } from '../../../nucleo/modelos/prevencao.modelo';

@Component({
  selector: 'app-prevencao-morador',
  standalone: true,
  imports: [CommonModule],
  template: `
    <h2>Prevenção e preparação</h2>

    <div *ngIf="orientacoes.length === 0" class="sm" style="padding: 12px 0;">
      Carregando orientações de prevenção...
    </div>

    <details *ngFor="let p of orientacoes" class="card">
      <summary>{{ p.titulo }}</summary>
      <p class="sm" style="margin: 6px 0 0;">{{ p.conteudo }}</p>
    </details>
  `,
  styles: []
})
export class ComponentePrevencaoMorador implements OnInit {
  orientacoes: OrientacaoPrevencao[] = [
    {
      id: 1,
      titulo: 'Antes: prepare-se',
      categoria: 'Antes: prepare-se',
      conteudo: 'Separe documentos, lanterna, água e remédios em uma mochila. Combine com a família um ponto de encontro seguro.',
      ordem_exibicao: 1
    },
    {
      id: 2,
      titulo: 'Durante: o que fazer',
      categoria: 'Durante: o que fazer',
      conteudo: 'Saia da casa se receber alerta de nível Emergência. Não volte para buscar objetos. Siga as orientações da Defesa Civil.',
      ordem_exibicao: 2
    },
    {
      id: 3,
      titulo: 'Depois: retorno',
      categoria: 'Depois: retorno',
      conteudo: 'Só volte quando o órgão liberar. Observe rachaduras novas e notifique pelo app.',
      ordem_exibicao: 3
    }
  ];

  constructor(private servicoPrevencao: ServicoPrevencao) {}

  ngOnInit(): void {
    this.servicoPrevencao.listarTodas().subscribe({
      next: (dados) => {
        if (dados && dados.length > 0) {
          this.orientacoes = dados;
        }
      },
      error: () => {}
    });
  }
}
