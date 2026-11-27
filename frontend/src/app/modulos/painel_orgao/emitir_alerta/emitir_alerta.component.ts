import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ServicoAlerta } from '../../../nucleo/servicos/alerta.service';
import { ServicoAreaRisco } from '../../../nucleo/servicos/area_risco.service';
import { ServicoAutenticacao } from '../../../nucleo/servicos/autenticacao.service';
import { AreaRisco } from '../../../nucleo/modelos/area_risco.modelo';
import { Alerta, NivelAlerta, GravidadeAlerta } from '../../../nucleo/modelos/alerta.modelo';

@Component({
  selector: 'app-emitir-alerta',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <h2>Emitir alerta</h2>
    <span class="sm">
      Perfil: {{ orgaoNome }} · autenticação em dois fatores ativa (RS001)
    </span>

    <!-- Card de Confirmação de Envio (com contagem real de moradores entregues) -->
    <div *ngIf="alertaRecemEmitido" class="card okc" style="margin-top: 10px;">
      <h3>✅ Alerta emitido</h3>
      <span class="sm">
        Entregue a {{ totalEntregues }} moradores cadastrados em {{ areaSelecionadaNome }}. Registro: autor, data e hora.
      </span>
    </div>

    <div *ngIf="mensagemErro" class="card al" style="margin-top: 10px;">
      <h3>⚠️ Erro</h3>
      <span class="sm">{{ mensagemErro }}</span>
    </div>

    <form (ngSubmit)="emitirAlerta()" style="margin-top: 10px;">
      <div class="row">
        <div>
          <label>Nível</label>
          <select [(ngModel)]="nivel" name="nivel">
            <option value="Atenção">Atenção</option>
            <option value="Alerta">Alerta</option>
            <option value="Emergência">Emergência</option>
          </select>
        </div>
        <div>
          <label>Gravidade</label>
          <select [(ngModel)]="gravidade" name="gravidade">
            <option value="Baixa">Baixa</option>
            <option value="Média">Média</option>
            <option value="Alta">Alta</option>
          </select>
        </div>
      </div>

      <label>Área de risco</label>
      <select [(ngModel)]="areaRiscoId" name="area_risco">
        <option *ngFor="let a of areas" [value]="a.id">{{ a.nome }}</option>
      </select>

      <label>Descrição e orientações</label>
      <textarea
        [(ngModel)]="descricao"
        name="descricao"
        required></textarea>

      <button
        type="submit"
        class="btn d"
        [disabled]="emitindo">
        {{ emitindo ? 'Emitindo e disparando canais...' : '🚨 Emitir alerta' }}
      </button>
    </form>

    <div *ngIf="alertaAtivoExistente" style="margin-top: 14px; border-top: 1px solid var(--ln); padding-top: 12px;">
      <span class="sm">Alerta ativo em vigência para esta área:</span>
      <div class="card al" style="margin-top: 6px;">
        <h3>⚠️ {{ alertaAtivoExistente.nivel }} – {{ alertaAtivoExistente.area_nome }}</h3>
        <span class="sm">{{ alertaAtivoExistente.descricao_orientacoes }}</span>
      </div>
      <button
        type="button"
        class="btn s"
        style="margin-top: 8px;"
        (click)="encerrarAlertaAtivo()">
        Encerrar alerta ativo
      </button>
    </div>
  `,
  styles: []
})
export class ComponenteEmitirAlerta implements OnInit {
  nivel: NivelAlerta = 'Atenção';
  gravidade: GravidadeAlerta = 'Baixa';
  areaRiscoId: number = 1;
  descricao: string = 'Risco de deslizamento devido às chuvas. Retire-se de casa e vá ao ponto de apoio.';

  areas: AreaRisco[] = [];
  emitindo: boolean = false;
  alertaRecemEmitido: boolean = false;
  totalEntregues: number = 0;
  areaSelecionadaNome: string = '';
  mensagemErro: string = '';
  alertaAtivoExistente: Alerta | null = null;

  constructor(
    private servicoAlerta: ServicoAlerta,
    private servicoAreaRisco: ServicoAreaRisco,
    private servicoAuth: ServicoAutenticacao
  ) {}

  get orgaoNome(): string {
    return this.servicoAuth.usuarioLogado?.orgao_instituicao || 'Defesa Civil de Maceió';
  }

  ngOnInit(): void {
    this.carregarAreas();
    this.verificarAlertaAtivo();
  }

  carregarAreas(): void {
    this.servicoAreaRisco.listarTodas().subscribe({
      next: (dados) => {
        this.areas = dados.filter(a => a.situacao !== 'Desativada');
        if (this.areas.length > 0) {
          this.areaRiscoId = this.areas[0].id;
        }
      },
      error: () => {}
    });
  }

  verificarAlertaAtivo(): void {
    this.servicoAlerta.obterAlertaAtivo().subscribe({
      next: (resposta) => {
        if (resposta.ativo && resposta.alerta) {
          this.alertaAtivoExistente = resposta.alerta;
        } else {
          this.alertaAtivoExistente = null;
        }
      },
      error: () => {}
    });
  }

  emitirAlerta(): void {
    this.emitindo = true;
    this.alertaRecemEmitido = false;
    this.mensagemErro = '';

    const areaObj = this.areas.find(a => a.id == this.areaRiscoId);
    this.areaSelecionadaNome = areaObj ? areaObj.nome : 'Área selecionada';

    this.servicoAlerta.emitirAlerta({
      nivel: this.nivel,
      gravidade: this.gravidade,
      area_risco: Number(this.areaRiscoId),
      descricao_orientacoes: this.descricao
    }).subscribe({
      next: (res) => {
        this.emitindo = false;
        this.alertaRecemEmitido = true;
        this.totalEntregues = res.total_entregues;
        this.alertaAtivoExistente = res.alerta;
      },
      error: (erro) => {
        this.emitindo = false;
        this.mensagemErro = erro?.error?.mensagem || 'Erro ao emitir alerta.';
      }
    });
  }

  encerrarAlertaAtivo(): void {
    if (!this.alertaAtivoExistente) return;
    this.servicoAlerta.encerrarAlerta(this.alertaAtivoExistente.id).subscribe({
      next: () => {
        this.alertaAtivoExistente = null;
        this.alertaRecemEmitido = false;
      },
      error: (erro) => {
        this.mensagemErro = erro?.error?.mensagem || 'Erro ao encerrar alerta.';
      }
    });
  }
}
