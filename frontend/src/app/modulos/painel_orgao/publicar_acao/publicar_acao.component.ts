import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ServicoAcao } from '../../../nucleo/servicos/acao.service';
import { ServicoAreaRisco } from '../../../nucleo/servicos/area_risco.service';
import { AcaoPublica, TipoAcao } from '../../../nucleo/modelos/acao.modelo';
import { AreaRisco } from '../../../nucleo/modelos/area_risco.modelo';

@Component({
  selector: 'app-publicar-acao',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <h2>Divulgação de Ações e Notícias do Órgão Público</h2>
    <span class="sm">Publicação de medidas de contenção e comunicados comunitários (RF005)</span>

    <div *ngIf="mensagemSucesso" class="card okc" style="margin-top: 10px;">
      <span class="sm">{{ mensagemSucesso }}</span>
    </div>

    <!-- Formulário de Publicação -->
    <div class="card" style="margin-top: 14px; max-width: 600px;">
      <h3>Nova Publicação</h3>
      <form (ngSubmit)="publicarAcao()">
        <label>Título da Ação ou Comunicado</label>
        <input type="text" [(ngModel)]="novaAcao.titulo" name="titulo" placeholder="Ex: Obra de contenção de barreira" required>

        <div class="row">
          <div>
            <label>Tipo</label>
            <select [(ngModel)]="novaAcao.tipo" name="tipo">
              <option value="Ação em andamento">Ação em andamento</option>
              <option value="Concluída">Concluída</option>
              <option value="Comunicado">Comunicado</option>
            </select>
          </div>
          <div>
            <label>Área Relacionada (Opcional)</label>
            <select [(ngModel)]="novaAcao.area_risco" name="area_risco">
              <option [ngValue]="null">Todas as áreas / Geral</option>
              <option *ngFor="let a of areas" [value]="a.id">{{ a.nome }}</option>
            </select>
          </div>
        </div>

        <label>Texto Informativo</label>
        <textarea [(ngModel)]="novaAcao.texto" name="texto" placeholder="Detalhes da intervenção ou comunicado..." required></textarea>

        <button type="submit" class="btn" [disabled]="salvando">
          {{ salvando ? 'Publicando...' : 'Publicar Ação / Notícia' }}
        </button>
      </form>
    </div>

    <!-- Listagem com opção de exclusão -->
    <h3 style="margin-top: 20px;">Ações Publicadas</h3>
    <div *ngFor="let a of acoes" class="card">
      <div style="display: flex; justify-content: space-between;">
        <b>{{ a.titulo }}</b>
        <span class="tag" [class.g]="a.tipo === 'Concluída'">{{ a.tipo }}</span>
      </div>
      <span class="sm">{{ a.nome_area || 'Todas as áreas' }} · {{ a.data_formatada }}</span>
      <p style="margin: 4px 0 8px;" class="sm">{{ a.texto }}</p>
      <button type="button" class="btn s" (click)="excluirAcao(a.id)" style="color: var(--dg);">Excluir Publicação</button>
    </div>
  `,
  styles: []
})
export class ComponentePublicarAcao implements OnInit {
  acoes: AcaoPublica[] = [];
  areas: AreaRisco[] = [];
  salvando: boolean = false;
  mensagemSucesso: string = '';

  novaAcao: Partial<AcaoPublica> = {
    titulo: '',
    texto: '',
    tipo: 'Ação em andamento',
    area_risco: null
  };

  constructor(
    private servicoAcao: ServicoAcao,
    private servicoAreaRisco: ServicoAreaRisco
  ) {}

  ngOnInit(): void {
    this.carregarDados();
  }

  carregarDados(): void {
    this.servicoAcao.listarTodas().subscribe(dados => this.acoes = dados);
    this.servicoAreaRisco.listarTodas().subscribe(ar => this.areas = ar);
  }

  publicarAcao(): void {
    this.salvando = true;
    this.mensagemSucesso = '';

    this.servicoAcao.publicar(this.novaAcao).subscribe({
      next: (criada) => {
        this.salvando = false;
        this.acoes.unshift(criada);
        this.mensagemSucesso = 'Ação publicada com sucesso para a comunidade!';
        this.novaAcao = { titulo: '', texto: '', tipo: 'Ação em andamento', area_risco: null };
      },
      error: () => this.salvando = false
    });
  }

  excluirAcao(id: number): void {
    this.servicoAcao.excluir(id).subscribe(() => {
      this.acoes = this.acoes.filter(a => a.id !== id);
    });
  }
}
