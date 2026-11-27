import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ServicoOcorrencia } from '../../../nucleo/servicos/ocorrencia.service';
import { Ocorrencia, SituacaoOcorrencia } from '../../../nucleo/modelos/ocorrencia.modelo';

@Component({
  selector: 'app-ocorrencias-painel',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <h2>Ocorrências notificadas</h2>

    <div *ngIf="ocorrencias.length === 0" class="sm" style="padding: 12px 0;">
      Nenhuma ocorrência notificada pela comunidade até o momento.
    </div>

    <div *ngFor="let o of ocorrencias" class="card">
      <div style="display: flex; justify-content: space-between; align-items: flex-start;">
        <div>
          <b>{{ o.tipo }}</b> <span class="sm">· {{ o.localizacao }}</span>
          <br>
          <span class="sm" style="color: var(--mu);">
            Informante: {{ o.morador_nome || 'Morador' }} ({{ o.morador_area || 'Área' }}) · {{ o.data_formatada }}
          </span>
        </div>
        <span *ngIf="o.foto_url">
          <a [href]="o.foto_url" target="_blank" class="sm" style="color: var(--ac);">📷 Ver foto</a>
        </span>
      </div>

      <p style="margin: 6px 0 0;" class="sm">{{ o.descricao }}</p>

      <div class="row" style="margin-top: 8px; align-items: center;">
        <div style="flex: 1;">
          <label style="margin: 0 0 2px; font-size: 11px;">Situação:</label>
          <select
            [ngModel]="o.situacao"
            (ngModelChange)="alterarSituacao(o, $event)">
            <option *ngFor="let st of opcoesSituacao" [value]="st">{{ st }}</option>
          </select>
        </div>
      </div>
    </div>

    <p class="sm" style="margin-top: 14px;">
      Envie uma ocorrência pelo app do morador e ela aparecerá aqui.
    </p>
  `,
  styles: []
})
export class ComponenteOcorrenciasPainel implements OnInit {
  ocorrencias: Ocorrencia[] = [];

  opcoesSituacao: SituacaoOcorrencia[] = [
    'Recebida',
    'Em análise',
    'Encaminhada',
    'Resolvida',
    'Improcedente'
  ];

  constructor(private servicoOcorrencia: ServicoOcorrencia) {}

  ngOnInit(): void {
    this.carregarOcorrencias();
  }

  carregarOcorrencias(): void {
    this.servicoOcorrencia.listarTodas().subscribe({
      next: (dados) => {
        this.ocorrencias = dados;
      },
      error: () => {}
    });
  }

  alterarSituacao(ocorrencia: Ocorrencia, novaSituacao: SituacaoOcorrencia): void {
    this.servicoOcorrencia.alterarSituacao(ocorrencia.id, novaSituacao).subscribe({
      next: (atualizada) => {
        ocorrencia.situacao = atualizada.situacao;
      },
      error: () => {}
    });
  }
}
