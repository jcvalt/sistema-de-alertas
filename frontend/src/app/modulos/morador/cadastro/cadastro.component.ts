import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { ServicoMorador } from '../../../nucleo/servicos/morador.service';
import { ServicoAutenticacao } from '../../../nucleo/servicos/autenticacao.service';
import { Morador } from '../../../nucleo/modelos/morador.modelo';

@Component({
  selector: 'app-cadastro-morador',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <h2>Meu cadastro</h2>
    <div class="card okc sm">
      🔒 Dados de saúde e mobilidade são sensíveis e usados só para agilizar o socorro (LGPD).
    </div>

    <div *ngIf="mensagemSucesso" class="card okc" style="margin-top: 10px;">
      <span class="sm">{{ mensagemSucesso }}</span>
    </div>

    <div *ngIf="mensagemErro" class="card al" style="margin-top: 10px;">
      <span class="sm">{{ mensagemErro }}</span>
    </div>

    <form (ngSubmit)="salvarAlteracoes()" style="margin-top: 10px;">
      <label>Nome completo</label>
      <input type="text" [(ngModel)]="morador.nome_completo" name="nome_completo" required>

      <label>CPF (não pode ser alterado)</label>
      <input type="text" [value]="morador.cpf" readonly>

      <label>Celular / WhatsApp</label>
      <input type="text" [(ngModel)]="morador.celular" name="celular" required>

      <label>Endereço</label>
      <input type="text" [(ngModel)]="morador.logradouro" name="logradouro" placeholder="Logradouro e número" required>

      <label>Área de risco vinculada</label>
      <input type="text" [value]="morador.nome_area_risco || 'Encosta do Pinheiro'" readonly>

      <div class="row">
        <div>
          <label>Pessoas na casa</label>
          <input type="number" [(ngModel)]="morador.quantidade_pessoas_residencia" name="quantidade_pessoas" min="1" required>
        </div>
        <div>
          <label>Cadeirantes</label>
          <input type="number" [(ngModel)]="morador.quantidade_cadeirantes" name="quantidade_cadeirantes" min="0">
        </div>
      </div>

      <label>Alguém doente ou com necessidade especial?</label>
      <select [(ngModel)]="morador.possui_necessidade_especial" name="possui_necessidade_especial">
        <option [ngValue]="false">Não</option>
        <option [ngValue]="true">Sim</option>
      </select>

      <div *ngIf="morador.possui_necessidade_especial" style="margin-top: 4px;">
        <label>Qual necessidade ou doença crônica? (LGPD - RS002)</label>
        <input
          type="text"
          [(ngModel)]="morador.descricao_necessidade_especial"
          name="descricao_necessidade_especial"
          placeholder="Ex: Hipertensão, Acamado, etc.">
      </div>

      <button
        type="submit"
        class="btn"
        [disabled]="salvando">
        {{ salvando ? 'Salvando...' : 'Salvar alterações' }}
      </button>
    </form>

    <p class="sm" style="margin-top: 12px;">
      Última atualização: {{ dataAtualizacaoFormatada }} · O histórico de alterações é mantido.
    </p>

    <button
      type="button"
      class="btn"
      (click)="fazerLogout()"
      style="margin-top: 10px; width: 100%; background: var(--dgb); border: 1px solid var(--dg); color: var(--dg); display: flex; align-items: center; justify-content: center; gap: 8px;">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>
      Sair da Conta
    </button>
  `,
  styles: []
})
export class ComponenteCadastroMorador implements OnInit {
  morador: Partial<Morador> = {
    nome_completo: 'Maria da Silva',
    cpf: '123.456.789-00',
    celular: '(82) 99999-0000',
    logradouro: 'Rua das Acácias, 120 – Pinheiro, Maceió/AL',
    nome_area_risco: 'Encosta do Pinheiro',
    quantidade_pessoas_residencia: 4,
    possui_cadeirante: true,
    quantidade_cadeirantes: 1,
    possui_necessidade_especial: false,
    descricao_necessidade_especial: ''
  };

  dataAtualizacaoFormatada: string = '12/09/2026';
  salvando: boolean = false;
  mensagemSucesso: string = '';
  mensagemErro: string = '';

  constructor(
    private servicoMorador: ServicoMorador,
    private servicoAuth: ServicoAutenticacao,
    private router: Router
  ) {}

  fazerLogout(): void {
    if (!confirm('Deseja realmente sair da sua conta?')) return;
    this.servicoAuth.logout();
    this.router.navigate(['/login']);
  }

  ngOnInit(): void {
    this.carregarDados();
  }

  carregarDados(): void {
    this.servicoMorador.obterMeuCadastro().subscribe({
      next: (dados) => {
        this.morador = dados;
        if (dados.data_ultima_atualizacao) {
          const dt = new Date(dados.data_ultima_atualizacao);
          this.dataAtualizacaoFormatada = dt.toLocaleDateString('pt-BR');
        }
      },
      error: () => {}
    });
  }

  salvarAlteracoes(): void {
    this.salvando = true;
    this.mensagemSucesso = '';
    this.mensagemErro = '';

    this.morador.possui_cadeirante = (this.morador.quantidade_cadeirantes || 0) > 0;

    this.servicoMorador.atualizarMeuCadastro(this.morador).subscribe({
      next: (dados) => {
        this.salvando = false;
        this.morador = dados;
        this.dataAtualizacaoFormatada = new Date().toLocaleDateString('pt-BR');
        this.mensagemSucesso = '✅ Atualizado em ' + this.dataAtualizacaoFormatada;
      },
      error: (erro) => {
        this.salvando = false;
        this.mensagemErro = erro?.error?.mensagem || 'Erro ao salvar alterações no cadastro.';
      }
    });
  }
}
