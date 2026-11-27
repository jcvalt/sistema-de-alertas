import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ServicoAreaRisco } from '../../../nucleo/servicos/area_risco.service';
import { AreaRisco, TipoRisco, NivelRisco } from '../../../nucleo/modelos/area_risco.modelo';

@Component({
  selector: 'app-areas-risco',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <h2>Áreas de risco</h2>

    <div class="scroll">
      <table>
        <thead>
          <tr>
            <th>Área</th>
            <th>Tipo</th>
            <th>Nível</th>
            <th>Situação</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          <tr *ngFor="let a of areas">
            <td>
              <b>{{ a.nome }}</b><br>
              <span class="sm">{{ a.bairro }} – {{ a.municipio }}</span>
            </td>
            <td>{{ a.tipo_risco }}</td>
            <td>
              <span class="tag" [class.r]="a.nivel_risco_atual === 'Alto'">
                {{ a.nivel_risco_atual }}
              </span>
            </td>
            <td>{{ a.situacao }}</td>
            <td>
              <button
                type="button"
                class="btn s"
                (click)="alternarSituacao(a)">
                {{ a.situacao === 'Desativada' ? 'Reativar' : 'Desativar' }}
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <p class="sm">Áreas não são excluídas: a situação preserva o histórico (RF002).</p>

    <!-- Botão e Formulário Completo de Nova Área (RF002) -->
    <button
      *ngIf="!exibirFormulario"
      type="button"
      class="btn"
      style="width: auto;"
      (click)="exibirFormulario = true">
      + Nova área
    </button>

    <div *ngIf="exibirFormulario" class="card" style="margin-top: 14px; max-width: 500px;">
      <h3>Cadastrar Nova Área de Risco (RF002)</h3>

      <div *ngIf="mensagemErro" class="card al sm">
        {{ mensagemErro }}
      </div>

      <form (ngSubmit)="salvarNovaArea()">
        <label>Nome da Área</label>
        <input type="text" [(ngModel)]="novaArea.nome" name="nome" placeholder="Ex: Encosta do Pinheiro" required>

        <div class="row">
          <div>
            <label>Bairro</label>
            <input type="text" [(ngModel)]="novaArea.bairro" name="bairro" placeholder="Ex: Pinheiro" required>
          </div>
          <div>
            <label>Município</label>
            <input type="text" [(ngModel)]="novaArea.municipio" name="municipio" placeholder="Ex: Maceió" required>
          </div>
        </div>

        <label>Localização / Delimitação Geográfica</label>
        <textarea [(ngModel)]="novaArea.delimitacao_geografica" name="delimitacao" placeholder="Coordenadas ou descrição do polígono de risco" required></textarea>

        <div class="row">
          <div>
            <label>Tipo de Risco</label>
            <select [(ngModel)]="novaArea.tipo_risco" name="tipo_risco">
              <option value="Deslizamento">Deslizamento</option>
              <option value="Alagamento">Alagamento</option>
            </select>
          </div>
          <div>
            <label>Nível de Risco Atual</label>
            <select [(ngModel)]="novaArea.nivel_risco_atual" name="nivel_risco">
              <option value="Baixo">Baixo</option>
              <option value="Médio">Médio</option>
              <option value="Alto">Alto</option>
            </select>
          </div>
        </div>

        <div style="display: flex; gap: 8px; margin-top: 12px;">
          <button type="submit" class="btn" style="margin-top: 0;">Salvar Área</button>
          <button type="button" class="btn s" (click)="exibirFormulario = false">Cancelar</button>
        </div>
      </form>
    </div>
  `,
  styles: []
})
export class ComponenteAreasRisco implements OnInit {
  areas: AreaRisco[] = [];
  exibirFormulario: boolean = false;
  mensagemErro: string = '';

  novaArea: Partial<AreaRisco> = {
    nome: '',
    bairro: '',
    municipio: 'Maceió',
    delimitacao_geografica: '',
    tipo_risco: 'Deslizamento',
    nivel_risco_atual: 'Baixo',
    situacao: 'Ativa'
  };

  constructor(private servicoAreaRisco: ServicoAreaRisco) {}

  ngOnInit(): void {
    this.carregarAreas();
  }

  carregarAreas(): void {
    this.servicoAreaRisco.listarTodas().subscribe({
      next: (dados) => {
        this.areas = dados;
      },
      error: () => {}
    });
  }

  alternarSituacao(area: AreaRisco): void {
    this.servicoAreaRisco.alternarSituacao(area.id).subscribe({
      next: (atualizada) => {
        area.situacao = atualizada.situacao;
      },
      error: () => {}
    });
  }

  salvarNovaArea(): void {
    this.mensagemErro = '';
    if (!this.novaArea.nome || !this.novaArea.bairro || !this.novaArea.delimitacao_geografica) {
      this.mensagemErro = 'Preencha todos os campos obrigatórios da área.';
      return;
    }

    this.servicoAreaRisco.cadastrar(this.novaArea).subscribe({
      next: (criada) => {
        this.areas.push(criada);
        this.exibirFormulario = false;
        this.novaArea = {
          nome: '',
          bairro: '',
          municipio: 'Maceió',
          delimitacao_geografica: '',
          tipo_risco: 'Deslizamento',
          nivel_risco_atual: 'Baixo',
          situacao: 'Ativa'
        };
      },
      error: (erro) => {
        this.mensagemErro = erro?.error?.mensagem || 'Erro ao cadastrar área de risco.';
      }
    });
  }
}
