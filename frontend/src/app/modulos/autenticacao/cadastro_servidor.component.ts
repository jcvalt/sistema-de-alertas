import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router, RouterModule } from '@angular/router';
import { ServicoAutenticacao } from '../../nucleo/servicos/autenticacao.service';

@Component({
  selector: 'app-cadastro-servidor',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  template: `
    <div class="stage" style="min-height: 80vh; align-items: center; padding: 20px 0;">
      <div class="card" style="max-width: 540px; width: 100%; margin: auto; padding: 26px;">
        <h2>
          <i class="fa-solid fa-user-shield" style="color: var(--ac); margin-right: 6px;"></i>
          Cadastro de Servidor Público
        </h2>
        <span class="sm">Credenciamento de Agentes da Defesa Civil e Corpo de Bombeiros</span>

        <div *ngIf="mensagemErro" class="card al" style="margin-top: 14px;">
          <h3><i class="fa-solid fa-triangle-exclamation"></i> Atenção</h3>
          <span class="sm">{{ mensagemErro }}</span>
        </div>

        <div *ngIf="mensagemSucesso" class="card okc" style="margin-top: 14px;">
          <h3><i class="fa-solid fa-circle-check"></i> Sucesso</h3>
          <span class="sm">{{ mensagemSucesso }}</span>
        </div>

        <form (ngSubmit)="cadastrarServidor()" style="margin-top: 16px;">
          <h3 style="font-size: 14px; border-bottom: 1px solid var(--ln); padding-bottom: 4px;">
            <i class="fa-solid fa-id-badge"></i> 1. Dados Pessoais e Funcionais
          </h3>

          <label>Nome Completo do Servidor *</label>
          <input
            type="text"
            [(ngModel)]="dados.nome_completo"
            name="nome_completo"
            placeholder="Ex: Cap. Carlos Oliveira"
            required>

          <div class="row">
            <div>
              <label>CPF *</label>
              <input
                type="text"
                [(ngModel)]="dados.cpf"
                name="cpf"
                placeholder="000.000.000-00"
                required>
            </div>
            <div>
              <label>Celular Funcional *</label>
              <input
                type="text"
                [(ngModel)]="dados.celular"
                name="celular"
                placeholder="(82) 99111-2233"
                required>
            </div>
          </div>

          <label>E-mail Institucional (@gov.br ou oficial) *</label>
          <input
            type="email"
            [(ngModel)]="dados.email"
            name="email"
            placeholder="servidor@defesacivil.al.gov.br"
            required>

          <div class="row">
            <div>
              <label>Senha Forte *</label>
              <input
                type="password"
                [(ngModel)]="dados.senha"
                name="senha"
                placeholder="Mínimo 6 caracteres"
                required>
            </div>
            <div>
              <label>Confirmar Senha *</label>
              <input
                type="password"
                [(ngModel)]="confirmarSenha"
                name="confirmarSenha"
                placeholder="Repita a senha"
                required>
            </div>
          </div>

          <h3 style="font-size: 14px; margin-top: 16px; border-bottom: 1px solid var(--ln); padding-bottom: 4px;">
            <i class="fa-solid fa-building-shield"></i> 2. Órgão e Lotação
          </h3>

          <label>Órgão / Instituição *</label>
          <select [(ngModel)]="dados.orgao_instituicao" name="orgao_instituicao" required>
            <option>Defesa Civil Municipal de Maceió</option>
            <option>Defesa Civil Estadual de Alagoas</option>
            <option>Corpo de Bombeiros Militar de Alagoas (CBMAL)</option>
            <option>SEMINFRA - Secretaria Municipal de Infraestrutura</option>
            <option>Secretaria Municipal de Meio Ambiente</option>
          </select>

          <div class="row">
            <div>
              <label>Cargo / Função</label>
              <input
                type="text"
                [(ngModel)]="dados.cargo_funcao"
                name="cargo_funcao"
                placeholder="Coordenador Operacional">
            </div>
            <div>
              <label>Matrícula Funcional</label>
              <input
                type="text"
                [(ngModel)]="dados.matricula_funcional"
                name="matricula_funcional"
                placeholder="DC-2026-088">
            </div>
          </div>

          <button
            type="submit"
            class="btn"
            [disabled]="carregando"
            style="margin-top: 18px;">
            <i class="fa-solid fa-shield"></i>
            {{ carregando ? 'Cadastrando Servidor...' : 'Concluir Credenciamento' }}
          </button>
        </form>

        <div style="margin-top: 16px; text-align: center;">
          <a routerLink="/login" style="color: var(--ac); font-weight: 600; text-decoration: none;">
            <i class="fa-solid fa-arrow-left"></i> Voltar para a Tela de Login
          </a>
        </div>
      </div>
    </div>
  `
})
export class ComponenteCadastroServidor {
  dados = {
    nome_completo: '',
    cpf: '',
    email: '',
    celular: '',
    senha: '',
    orgao_instituicao: 'Defesa Civil Municipal de Maceió',
    cargo_funcao: 'Coordenador Operacional',
    matricula_funcional: 'DC-2026-088'
  };
  confirmarSenha = '';
  carregando = false;
  mensagemErro = '';
  mensagemSucesso = '';

  constructor(
    private servicoAuth: ServicoAutenticacao,
    private router: Router
  ) {}

  cadastrarServidor(): void {
    this.mensagemErro = '';
    this.mensagemSucesso = '';

    if (!this.dados.nome_completo || !this.dados.cpf || !this.dados.email || !this.dados.senha) {
      this.mensagemErro = 'Preencha todos os campos obrigatórios (*).';
      return;
    }

    if (this.dados.senha !== this.confirmarSenha) {
      this.mensagemErro = 'A confirmação de senha não confere com a senha informada.';
      return;
    }

    this.carregando = true;
    this.servicoAuth.cadastrarServidor(this.dados).subscribe({
      next: () => {
        this.carregando = false;
        this.mensagemSucesso = 'Servidor credenciado com sucesso! Redirecionando...';
        setTimeout(() => {
          this.router.navigate(['/painel/alerta']);
        }, 1200);
      },
      error: (err) => {
        this.carregando = false;
        this.mensagemErro = err?.error?.mensagem || 'Erro ao realizar cadastro de servidor público.';
      }
    });
  }
}
