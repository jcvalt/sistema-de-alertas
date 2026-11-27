import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ServicoSensor } from '../../../nucleo/servicos/sensor.service';
import { ServicoAreaRisco } from '../../../nucleo/servicos/area_risco.service';
import { SensorMonitoramento, AvisoSensor } from '../../../nucleo/modelos/sensor.modelo';
import { AreaRisco } from '../../../nucleo/modelos/area_risco.modelo';

@Component({
  selector: 'app-sensores-painel',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <h2>Sensores e Monitoramento de Risco</h2>
    <span class="sm">Integração e recepção de dados de telemetria ambiental (RF007, Tópico 3 da Ata)</span>

    <!-- Avisos Pendentes Disparados por Leituras Críticas -->
    <h3 style="margin-top: 14px;">⚠️ Avisos Gerados por Limites Excedidos</h3>
    <div *ngIf="avisos.length === 0" class="sm" style="padding: 6px 0;">
      Nenhum aviso crítico disparado no momento. Todos os sensores dentro dos limites de referência.
    </div>

    <div *ngFor="let av of avisos" class="card al">
      <div style="display: flex; justify-content: space-between;">
        <b>{{ av.identificacao_sensor }} ({{ av.tipo_sensor }})</b>
        <span class="tag r">{{ av.situacao }}</span>
      </div>
      <span class="sm">{{ av.nome_area }} · {{ av.data_hora_aviso | date:'dd/MM/yyyy HH:mm' }}</span>
      <p style="margin: 4px 0 0;" class="sm">{{ av.descricao_aviso }}</p>
      <div style="margin-top: 8px; display: flex; gap: 6px;" *ngIf="av.situacao === 'Pendente'">
        <button type="button" class="btn s" (click)="avaliarAviso(av, 'Avaliado')">Marcar como Avaliado</button>
        <button type="button" class="btn s" (click)="avaliarAviso(av, 'Descartado')">Descartar</button>
      </div>
    </div>

    <!-- Tabela de Sensores Cadastrados -->
    <h3 style="margin-top: 18px;">Sensores Cadastrados</h3>
    <div class="scroll">
      <table>
        <thead>
          <tr>
            <th>Identificação</th>
            <th>Tipo do Sensor (Texto Livre)</th>
            <th>Área Vinculada</th>
            <th>Limite Máximo</th>
            <th>Situação</th>
          </tr>
        </thead>
        <tbody>
          <tr *ngFor="let s of sensores">
            <td><b>{{ s.identificacao }}</b></td>
            <td>{{ s.tipo_sensor }}</td>
            <td>{{ s.nome_area }}</td>
            <td>{{ s.limite_referencia_maximo }} {{ s.unidade_medida }}</td>
            <td><span class="tag g">{{ s.situacao }}</span></td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Formulário de Cadastro de Novo Sensor -->
    <button
      *ngIf="!exibirFormulario"
      type="button"
      class="btn"
      style="width: auto; margin-top: 12px;"
      (click)="exibirFormulario = true"
    >+ Cadastrar Novo Sensor</button>

    <div *ngIf="exibirFormulario" class="card" style="margin-top: 14px; max-width: 500px;">
      <h3>Novo Sensor de Monitoramento (RF007)</h3>
      <form (ngSubmit)="cadastrarSensor()">
        <label>Identificação / Código</label>
        <input type="text" [(ngModel)]="novoSensor.identificacao" name="identificacao" placeholder="Ex: SNS-PIN-02" required>

        <label>Tipo do Sensor (Texto Livre conforme Ata)</label>
        <input type="text" [(ngModel)]="novoSensor.tipo_sensor" name="tipo_sensor" placeholder="Ex: Pluviômetro, Sensor de Fissura..." required>

        <label>Área de Risco Vinculada</label>
        <select [(ngModel)]="novoSensor.area_risco" name="area_risco">
          <option *ngFor="let a of areas" [value]="a.id">{{ a.nome }}</option>
        </select>

        <div class="row">
          <div>
            <label>Limite Máximo</label>
            <input type="number" [(ngModel)]="novoSensor.limite_referencia_maximo" name="limite" step="0.01" required>
          </div>
          <div>
            <label>Unidade de Medida</label>
            <input type="text" [(ngModel)]="novoSensor.unidade_medida" name="unidade" placeholder="Ex: mm/h, mm, cm" required>
          </div>
        </div>

        <div style="display: flex; gap: 8px; margin-top: 12px;">
          <button type="submit" class="btn" style="margin-top: 0;">Salvar Sensor</button>
          <button type="button" class="btn s" (click)="exibirFormulario = false">Cancelar</button>
        </div>
      </form>
    </div>
  `,
  styles: []
})
export class ComponenteSensoresPainel implements OnInit {
  sensores: SensorMonitoramento[] = [];
  avisos: AvisoSensor[] = [];
  areas: AreaRisco[] = [];
  exibirFormulario = false;

  novoSensor: Partial<SensorMonitoramento> = {
    identificacao: '',
    tipo_sensor: '',
    area_risco: 1,
    limite_referencia_maximo: 50.0,
    unidade_medida: 'mm/h'
  };

  constructor(private servicoSensor: ServicoSensor,
              private servicoAreaRisco: ServicoAreaRisco) {}

  ngOnInit(): void {
    this.carregarDados();
  }

  private carregarDados(): void {
    this.servicoSensor.listarTodos().subscribe(s => this.sensores = s);
    this.servicoSensor.listarAvisos().subscribe(a => this.avisos = a);
    this.servicoAreaRisco.listarTodas().subscribe(ar => {
      this.areas = ar;
      if (this.areas.length > 0) {
        this.novoSensor.area_risco = this.areas[0].id;
      }
    });
  }

  avaliarAviso(aviso: AvisoSensor, novaSituacao: 'Avaliado' | 'Descartado'): void {
    this.servicoSensor.avaliarAviso(aviso.id, novaSituacao).subscribe(atualizado => {
      aviso.situacao = atualizado.situacao;
    });
  }

  cadastrarSensor(): void {
    this.servicoSensor.cadastrar(this.novoSensor).subscribe(criado => {
      this.sensores.push(criado);
      this.exibirFormulario = false;
      this.novoSensor = {
        identificacao: '',
        tipo_sensor: '',
        area_risco: this.areas[0]?.id || 1,
        limite_referencia_maximo: 50.0,
        unidade_medida: 'mm/h'
      };
    });
  }
}
