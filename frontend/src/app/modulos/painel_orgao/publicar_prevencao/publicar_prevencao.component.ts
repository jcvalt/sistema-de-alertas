import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ServicoPrevencao } from '../../../nucleo/servicos/prevencao.service';
import { OrientacaoPrevencao, CategoriaPrevencao } from '../../../nucleo/modelos/prevencao.modelo';

@Component({
  selector: 'app-publicar-prevencao',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <h2>Orientações de Prevenção e Preparação</h2>
    <span class="sm">Gestão dos guias de segurança comunitária (Antes, Durante e Depois) (RF006)</span>

    <div *ngIf="mensagemSucesso" class="card okc" style="margin-top: 10px;">
      <span class="sm">{{ mensagemSucesso }}</span>
    </div>

    <!-- Formulário de Nova Orientação -->
    <div class="card" style="margin-top: 14px; max-width: 600px;">
      <h3>Cadastrar Guia de Prevenção</h3>
      <form (ngSubmit)="salvarOrientacao()">
        <label>Título</label>
        <input type="text" [(ngModel)]="novaOrientacao.titulo" name="titulo" placeholder="Ex: Antes: prepare-se" required>

        <label>Categoria do Guia</label>
        <select [(ngModel)]="novaOrientacao.categoria" name="categoria">
          <option value="Antes: prepare-se">Antes: prepare-se</option>
          <option value="Durante: o que fazer">Durante: o que fazer</option>
          <option value="Depois: retorno">Depois: retorno</option>
        </select>

        <label>Conteúdo e Instruções à População</label>
        <textarea [(ngModel)]="novaOrientacao.conteudo" name="conteudo" placeholder="Orientações de evacuação, kit de emergência..." required></textarea>

        <button type="submit" class="btn" [disabled]="salvando">
          {{ salvando ? 'Salvando...' : 'Salvar Guia de Prevenção' }}
        </button>
      </form>
    </div>

    <!-- Listagem -->
    <h3 style="margin-top: 20px;">Guias Ativos</h3>
    <div *ngFor="let p of orientacoes" class="card">
      <div style="display: flex; justify-content: space-between;">
        <b>{{ p.titulo }}</b>
        <span class="tag">{{ p.categoria }}</span>
      </div>
      <p class="sm" style="margin: 6px 0 8px;">{{ p.conteudo }}</p>
      <button type="button" class="btn s" (click)="excluirOrientacao(p.id)" style="color: var(--dg);">Excluir Guia</button>
    </div>
  `,
  styles: []
})
export class ComponentePublicarPrevencao implements OnInit {
  orientacoes: OrientacaoPrevencao[] = [];
  salvando: boolean = false;
  mensagemSucesso: string = '';

  novaOrientacao: Partial<OrientacaoPrevencao> = {
    titulo: '',
    categoria: 'Antes: prepare-se',
    conteudo: '',
    ordem_exibicao: 1
  };

  constructor(private servicoPrevencao: ServicoPrevencao) {}

  ngOnInit(): void {
    this.carregarDados();
  }

  carregarDados(): void {
    this.servicoPrevencao.listarTodas().subscribe(dados => this.orientacoes = dados);
  }

  salvarOrientacao(): void {
    this.salvando = true;
    this.mensagemSucesso = '';

    this.servicoPrevencao.publicar(this.novaOrientacao).subscribe({
      next: (criada) => {
        this.salvando = false;
        this.orientacoes.push(criada);
        this.mensagemSucesso = 'Guia de prevenção publicado com sucesso!';
        this.novaOrientacao = { titulo: '', categoria: 'Antes: prepare-se', conteudo: '', ordem_exibicao: 1 };
      },
      error: () => this.salvando = false
    });
  }

  excluirOrientacao(id: number): void {
    this.servicoPrevencao.excluir(id).subscribe(() => {
      this.orientacoes = this.orientacoes.filter(o => o.id !== id);
    });
  }
}
