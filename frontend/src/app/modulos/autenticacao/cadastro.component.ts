import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router, RouterModule } from '@angular/router';
import { HttpClient } from '@angular/common/http';
import { ServicoAutenticacao } from '../../nucleo/servicos/autenticacao.service';
import { AreaRisco } from '../../nucleo/modelos/area_risco.modelo';

@Component({
  selector: 'app-cadastro',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  template: `
    <div class="stage" style="min-height: 80vh; align-items: center; padding: 20px 0;">
      <div class="card" style="max-width: 560px; width: 100%; margin: auto; padding: 26px;">
        <h2>
          <i class="fa-solid fa-user-plus" style="color: var(--ac); margin-right: 6px;"></i>
          Cadastro de Cidadão / Morador
        </h2>
        <span class="sm">Cadastre sua residência para receber alertas da Defesa Civil e apoio prioritário</span>

        <div *ngIf="mensagemErro" class="card al" style="margin-top: 14px;">
          <h3><i class="fa-solid fa-triangle-exclamation"></i> Atenção</h3>
          <span class="sm">{{ mensagemErro }}</span>
        </div>

        <div *ngIf="mensagemSucesso" class="card okc" style="margin-top: 14px;">
          <h3><i class="fa-solid fa-circle-check"></i> Sucesso</h3>
          <span class="sm">{{ mensagemSucesso }}</span>
        </div>

        <form (ngSubmit)="cadastrar()" style="margin-top: 16px;">
          <h3 style="font-size: 14px; border-bottom: 1px solid var(--ln); padding-bottom: 4px;">
            <i class="fa-solid fa-id-card"></i> 1. Dados de Acesso e Identificação
          </h3>

          <label>Nome Completo *</label>
          <input
            type="text"
            [(ngModel)]="dados.nome_completo"
            name="nome_completo"
            placeholder="Ex: Maria da Silva"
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
              <label>Celular / WhatsApp *</label>
              <input
                type="text"
                [(ngModel)]="dados.celular"
                name="celular"
                placeholder="(82) 99999-9999"
                required>
            </div>
          </div>

          <label>E-mail *</label>
          <input
            type="email"
            [(ngModel)]="dados.email"
            name="email"
            placeholder="seuemail@exemplo.com"
            required>

          <div class="row">
            <div>
              <label>Senha *</label>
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

          <h3 style="font-size: 14px; margin-top: 18px; border-bottom: 1px solid var(--ln); padding-bottom: 4px;">
            <i class="fa-solid fa-map-location-dot"></i> 2. Endereço e Localização de Risco
          </h3>

          <label>Área de Risco Onde Reside *</label>
          <select [(ngModel)]="dados.area_risco_id" name="area_risco_id" required>
            <option [ngValue]="null">Selecione sua área de risco...</option>
            <option *ngFor="let area of areasRisco" [ngValue]="area.id">
              {{ area.nome }} ({{ area.bairro }})
            </option>
          </select>

          <label>Endereço / Logradouro e Número</label>
          <input
            type="text"
            [(ngModel)]="dados.logradouro"
            name="logradouro"
            placeholder="Ex: Rua das Acácias, 120"
            required>

          <div class="row">
            <div>
              <label>Bairro</label>
              <input
                type="text"
                [(ngModel)]="dados.bairro"
                name="bairro"
                placeholder="Pinheiro"
                required>
            </div>
            <div>
              <label>CEP</label>
              <input
                type="text"
                [(ngModel)]="dados.cep"
                name="cep"
                placeholder="57000-000">
            </div>
          </div>

          <h3 style="font-size: 14px; margin-top: 18px; border-bottom: 1px solid var(--ln); padding-bottom: 4px;">
            <i class="fa-solid fa-users"></i> 3. Composição Familiar e Socorro Prioritário (LGPD)
          </h3>

          <div class="row">
            <div>
              <label>Pessoas na Residência</label>
              <input
                type="number"
                [(ngModel)]="dados.quantidade_pessoas_residencia"
                name="quantidade_pessoas_residencia"
                min="1">
            </div>
            <div>
              <label>Cadeirantes</label>
              <input
                type="number"
                [(ngModel)]="dados.quantidade_cadeirantes"
                name="quantidade_cadeirantes"
                min="0">
            </div>
          </div>

          <label>Alguém com necessidade especial ou mobilidade reduzida?</label>
          <select [(ngModel)]="dados.possui_necessidade_especial" name="possui_necessidade_especial">
            <option [ngValue]="false">Não</option>
            <option [ngValue]="true">Sim (requer apoio prioritário)</option>
          </select>

          <button
            type="submit"
            class="btn"
            [disabled]="carregando"
            style="margin-top: 18px;">
            <i class="fa-solid fa-check"></i>
            {{ carregando ? 'Cadastrando Morador...' : 'Concluir Cadastro de Cidadão' }}
          </button>
        </form>

        <div style="margin-top: 16px; text-align: center;">
          <a routerLink="/login" style="color: var(--ac); font-weight: 600; text-decoration: none;">
            <i class="fa-solid fa-arrow-left"></i> Já tem conta? Fazer Login
          </a>
        </div>
      </div>
    </div>
  `,
  styles: []
})
export class ComponenteCadastro implements OnInit {
  dados = {
    nome_completo: '',
    cpf: '',
    email: '',
    celular: '',
    senha: '',
    area_risco_id: null as number | null,
    logradouro: 'Rua das Acácias, 120',
    bairro: 'Pinheiro',
    municipio: 'Maceió',
    estado: 'AL',
    cep: '57000-000',
    quantidade_pessoas_residencia: 1,
    possui_cadeirante: false,
    quantidade_cadeirantes: 0,
    possui_necessidade_especial: false
  };

  confirmarSenha: string = '';
  carregando: boolean = false;
  mensagemErro: string = '';
  mensagemSucesso: string = '';
  areasRisco: AreaRisco[] = [];

  constructor(
    private servicoAuth: ServicoAutenticacao,
    private http: HttpClient,
    private router: Router
  ) {}

  ngOnInit(): void {
    this.carregarAreasRisco();
  }

  carregarAreasRisco(): void {
    this.http.get<any>('/api/areas-risco/').subscribe({
      next: (dados) => {
        this.areasRisco = Array.isArray(dados) ? dados : (dados.results || []);
        if (this.areasRisco.length > 0 && !this.dados.area_risco_id) {
          this.dados.area_risco_id = this.areasRisco[0].id;
        }
      },
      error: () => {
        this.areasRisco = [
          { id: 1, nome: 'Encosta do Pinheiro', bairro: 'Pinheiro', municipio: 'Maceió', delimitacao_geografica: '', tipo_risco: 'Deslizamento', nivel_risco_atual: 'Alto', situacao: 'Ativa' },
          { id: 2, nome: 'Grotão do Mutange', bairro: 'Mutange', municipio: 'Maceió', delimitacao_geografica: '', tipo_risco: 'Deslizamento', nivel_risco_atual: 'Médio', situacao: 'Ativa' },
          { id: 3, nome: 'Baixa do Jaraguá', bairro: 'Jaraguá', municipio: 'Maceió', delimitacao_geografica: '', tipo_risco: 'Alagamento', nivel_risco_atual: 'Baixo', situacao: 'Ativa' }
        ];
        this.dados.area_risco_id = 1;
      }
    });
  }

  cadastrar(): void {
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

    this.dados.possui_cadeirante = this.dados.quantidade_cadeirantes > 0;

    this.carregando = true;
    this.servicoAuth.cadastrar(this.dados).subscribe({
      next: () => {
        this.carregando = false;
        this.mensagemSucesso = 'Cadastro realizado com sucesso! Conectando ao sistema...';
        setTimeout(() => {
          this.router.navigate(['/morador/inicio']);
        }, 1200);
      },
      error: (erro) => {
        this.carregando = false;
        if (erro?.error && typeof erro.error === 'object') {
          this.mensagemErro = Object.values(erro.error).flat().join(' ');
        } else {
          this.mensagemErro = 'Erro ao realizar cadastro. Tente novamente.';
        }
      }
    });
  }
}
