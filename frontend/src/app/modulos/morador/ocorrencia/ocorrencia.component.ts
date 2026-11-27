import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ServicoOcorrencia } from '../../../nucleo/servicos/ocorrencia.service';
import { Ocorrencia, TipoOcorrencia } from '../../../nucleo/modelos/ocorrencia.modelo';

@Component({
  selector: 'app-ocorrencia-morador',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <h2>Notificar ocorrência</h2>
    <span class="sm">Isto não é um alerta: o órgão responsável avalia e decide as providências.</span>

    <div *ngIf="mensagemSucesso" class="card okc" style="margin-top: 10px;">
      <h3>✅ Ocorrência Enviada</h3>
      <span class="sm">{{ mensagemSucesso }}</span>
    </div>

    <div *ngIf="mensagemErro" class="card al" style="margin-top: 10px;">
      <h3>⚠️ Não foi possível enviar</h3>
      <span class="sm">{{ mensagemErro }}</span>
    </div>

    <form (ngSubmit)="enviarOcorrencia()" style="margin-top: 10px;">
      <label>Tipo</label>
      <select [(ngModel)]="tipoSelecionado" name="tipo">
        <option *ngFor="let t of tiposOcorrencia" [value]="t">{{ t }}</option>
      </select>

      <label>Localização</label>
      <input
        type="text"
        [(ngModel)]="localizacao"
        name="localizacao"
        placeholder="Endereço ou ponto no mapa"
        required>

      <label>Descrição</label>
      <textarea
        [(ngModel)]="descricao"
        name="descricao"
        placeholder="O que você viu?"
        required></textarea>

      <label>Fotos (opcional)</label>
      <input
        type="file"
        #inputFoto
        (change)="aoSelecionarFoto($event)"
        accept="image/*"
        style="display: none;">
      <button
        type="button"
        class="btn s"
        (click)="inputFoto.click()">
        {{ fotoSelecionada ? '📷 1 foto anexada (' + fotoSelecionada.name + ')' : '📷 Anexar fotos' }}
      </button>

      <button
        type="submit"
        class="btn"
        [disabled]="enviando">
        {{ enviando ? 'Enviando ao órgão...' : 'Enviar ao órgão responsável' }}
      </button>
    </form>

    <h3 style="margin-top: 18px">Minhas notificações</h3>
    <div *ngIf="minhasOcorrencias.length === 0" class="sm" style="padding: 8px 0;">
      Nenhuma ocorrência enviada até o momento.
    </div>

    <div *ngFor="let o of minhasOcorrencias" class="card">
      <b>{{ o.tipo }}</b><br>
      <span class="sm">{{ o.localizacao }}</span><br>
      <span class="tag" [class.g]="o.situacao === 'Resolvida'" [class.r]="o.situacao === 'Improcedente'">
        {{ o.situacao }}
      </span>
      <span *ngIf="o.parecer_orgao" class="sm" style="display: block; margin-top: 4px; color: var(--mu);">
        Parecer da Defesa Civil: {{ o.parecer_orgao }}
      </span>
    </div>
  `,
  styles: []
})
export class ComponenteOcorrenciaMorador implements OnInit {
  tiposOcorrencia: TipoOcorrencia[] = [
    'Rachadura em casa',
    'Solo cedendo',
    'Muro ou barreira danificado',
    'Água barrenta em nascente',
    'Outro'
  ];

  tipoSelecionado: TipoOcorrencia = 'Rachadura em casa';
  localizacao: string = '';
  descricao: string = '';
  fotoSelecionada: File | null = null;
  enviando: boolean = false;
  mensagemSucesso: string = '';
  mensagemErro: string = '';

  minhasOcorrencias: Ocorrencia[] = [];

  constructor(private servicoOcorrencia: ServicoOcorrencia) {}

  ngOnInit(): void {
    this.carregarMinhasOcorrencias();
  }

  carregarMinhasOcorrencias(): void {
    this.servicoOcorrencia.obterMinhasOcorrencias().subscribe({
      next: (dados) => {
        this.minhasOcorrencias = dados;
      },
      error: () => {}
    });
  }

  aoSelecionarFoto(evento: any): void {
    const arquivo = evento.target.files?.[0];
    if (arquivo) {
      this.fotoSelecionada = arquivo;
    }
  }

  enviarOcorrencia(): void {
    if (!this.localizacao || !this.descricao) {
      this.mensagemErro = 'Preencha a localização e a descrição da ocorrência.';
      return;
    }

    this.enviando = true;
    this.mensagemSucesso = '';
    this.mensagemErro = '';

    const formData = new FormData();
    formData.append('tipo', this.tipoSelecionado);
    formData.append('localizacao', this.localizacao);
    formData.append('descricao', this.descricao);
    if (this.fotoSelecionada) {
      formData.append('foto', this.fotoSelecionada);
    }

    this.servicoOcorrencia.notificarOcorrencia(formData).subscribe({
      next: (nova) => {
        this.enviando = false;
        this.mensagemSucesso = 'Ocorrência recebida com sucesso. O órgão responsável foi notificado para análise.';
        this.minhasOcorrencias.unshift(nova);
        this.descricao = '';
        this.localizacao = '';
        this.fotoSelecionada = null;
      },
      error: (erro) => {
        this.enviando = false;
        // RNF05: Em caso de falha de conexão, salva na fila offline
        if (!navigator.onLine) {
          this.servicoOcorrencia.enfileirarOcorrenciaOffline({
            tipo: this.tipoSelecionado,
            localizacao: this.localizacao,
            descricao: this.descricao
          });
          this.mensagemSucesso = 'Sem conexão no momento. A ocorrência foi guardada e será reenviada automaticamente quando a rede voltar (RNF05).';
          this.descricao = '';
          this.localizacao = '';
        } else {
          this.mensagemErro = erro?.error?.mensagem || 'Falha ao enviar ocorrência. Verifique os dados.';
        }
      }
    });
  }
}
