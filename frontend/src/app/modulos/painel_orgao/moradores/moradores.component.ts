import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ServicoMorador } from '../../../nucleo/servicos/morador.service';
import { ServicoAreaRisco } from '../../../nucleo/servicos/area_risco.service';
import { MoradorTabelaConsulta } from '../../../nucleo/modelos/morador.modelo';
import { AreaRisco } from '../../../nucleo/modelos/area_risco.modelo';

@Component({
  selector: 'app-moradores-consulta',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <h2>Moradores por área</h2>

    <label>Filtrar por área de risco</label>
    <select [(ngModel)]="filtroArea" (change)="filtrarMoradores()">
      <option value="-1">Todas</option>
      <option *ngFor="let a of areas" [value]="a.id">{{ a.nome }}</option>
    </select>

    <div class="scroll" style="margin-top: 10px;">
      <table>
        <thead>
          <tr>
            <th>Endereço</th>
            <th>Pessoas</th>
            <th>Cadeirante</th>
            <th>Doente / especial</th>
            <th>Atualizado</th>
          </tr>
        </thead>
        <tbody>
          <tr *ngFor="let m of moradoresFiltrados">
            <td>{{ m.endereco }}</td>
            <td>{{ m.pessoas }}</td>
            <td>
              <span *ngIf="m.cadeirante !== 'Não'" class="tag r">{{ m.cadeirante }}</span>
              <span *ngIf="m.cadeirante === 'Não'">Não</span>
            </td>
            <td>
              <span *ngIf="m.doente_especial !== 'Não'" class="tag r">{{ m.doente_especial }}</span>
              <span *ngIf="m.doente_especial === 'Não'">Não</span>
            </td>
            <td>{{ m.atualizado }}</td>
          </tr>
          <tr *ngIf="moradoresFiltrados.length === 0">
            <td colspan="5" class="sm" style="text-align: center; padding: 16px;">
              Nenhum morador cadastrado na área selecionada.
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <p class="sm" style="margin-top: 12px;">
      🔒 Todo acesso a esta consulta é registrado (usuário, data e hora). Datas antigas indicam cadastro a revalidar (RF009, RS003, RS005).
    </p>
  `,
  styles: []
})
export class ComponenteMoradoresConsulta implements OnInit {
  filtroArea: string = '-1';
  areas: AreaRisco[] = [];
  moradoresFiltrados: MoradorTabelaConsulta[] = [];

  constructor(
    private servicoMorador: ServicoMorador,
    private servicoAreaRisco: ServicoAreaRisco
  ) {}

  ngOnInit(): void {
    this.carregarAreas();
    this.filtrarMoradores();
  }

  carregarAreas(): void {
    this.servicoAreaRisco.listarTodas().subscribe({
      next: (dados) => {
        this.areas = dados;
      },
      error: () => {}
    });
  }

  filtrarMoradores(): void {
    this.servicoMorador.consultarMoradoresEmergencia(this.filtroArea).subscribe({
      next: (dados) => {
        this.moradoresFiltrados = dados;
      },
      error: () => {}
    });
  }
}
