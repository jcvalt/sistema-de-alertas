import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { Usuario, PerfilUsuario } from '../../../nucleo/modelos/usuario.modelo';

@Component({
  selector: 'app-usuarios-painel',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <h2>Gestão de Usuários e Perfis de Acesso</h2>
    <span class="sm">Controle de operadores do órgão, moradores e administradores (RF008)</span>

    <div *ngIf="mensagemSucesso" class="card okc" style="margin-top: 10px;">
      <span class="sm">{{ mensagemSucesso }}</span>
    </div>

    <div *ngIf="mensagemErro" class="card al" style="margin-top: 10px;">
      <span class="sm">{{ mensagemErro }}</span>
    </div>

    <!-- Tabela de Usuários -->
    <div class="scroll" style="margin-top: 14px;">
      <table>
        <thead>
          <tr>
            <th>Nome</th>
            <th>CPF</th>
            <th>E-mail</th>
            <th>Perfil</th>
            <th>Órgão</th>
            <th>Situação</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          <tr *ngFor="let u of usuarios">
            <td><b>{{ u.nome_completo }}</b></td>
            <td>{{ u.cpf }}</td>
            <td>{{ u.email }}</td>
            <td><span class="tag">{{ u.perfil }}</span></td>
            <td>{{ u.orgao_instituicao || '—' }}</td>
            <td>
              <span class="tag" [class.g]="u.situacao === 'ativo'" [class.r]="u.situacao === 'inativo'">
                {{ u.situacao }}
              </span>
            </td>
            <td>
              <button
                type="button"
                class="btn s"
                (click)="alternarSituacao(u)">
                {{ u.situacao === 'ativo' ? 'Inativar' : 'Ativar' }}
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <p class="sm" style="margin-top: 8px;">
      Usuários não são excluídos do sistema: a situação preserva o histórico de operações (RF008).
    </p>

    <!-- Cadastro de Novo Usuário -->
    <button
      *ngIf="!exibirFormulario"
      type="button"
      class="btn"
      style="width: auto; margin-top: 12px;"
      (click)="exibirFormulario = true">
      + Cadastrar Novo Usuário
    </button>

    <div *ngIf="exibirFormulario" class="card" style="margin-top: 14px; max-width: 500px;">
      <h3>Novo Usuário</h3>
      <form (ngSubmit)="cadastrarUsuario()">
        <label>Nome Completo</label>
        <input type="text" [(ngModel)]="novoUsuario.nome_completo" name="nome" required>

        <div class="row">
          <div>
            <label>CPF</label>
            <input type="text" [(ngModel)]="novoUsuario.cpf" name="cpf" placeholder="000.000.000-00" required>
          </div>
          <div>
            <label>Celular</label>
            <input type="text" [(ngModel)]="novoUsuario.celular" name="celular" placeholder="(82) 90000-0000" required>
          </div>
        </div>

        <label>E-mail</label>
        <input type="email" [(ngModel)]="novoUsuario.email" name="email" required>

        <div class="row">
          <div>
            <label>Perfil</label>
            <select [(ngModel)]="novoUsuario.perfil" name="perfil">
              <option value="morador">Morador</option>
              <option value="orgao_responsavel">Órgão Responsável (2FA)</option>
              <option value="administrador">Administrador</option>
            </select>
          </div>
          <div *ngIf="novoUsuario.perfil === 'orgao_responsavel'">
            <label>Instituição / Órgão</label>
            <input type="text" [(ngModel)]="novoUsuario.orgao_instituicao" name="orgao" placeholder="Ex: Defesa Civil Maceió">
          </div>
        </div>

        <div style="display: flex; gap: 8px; margin-top: 12px;">
          <button type="submit" class="btn" style="margin-top: 0;">Salvar Usuário</button>
          <button type="button" class="btn s" (click)="exibirFormulario = false">Cancelar</button>
        </div>
      </form>
    </div>
  `,
  styles: []
})
export class ComponenteUsuariosPainel implements OnInit {
  usuarios: Usuario[] = [];
  exibirFormulario: boolean = false;
  mensagemSucesso: string = '';
  mensagemErro: string = '';

  novoUsuario: Partial<Usuario> = {
    nome_completo: '',
    cpf: '',
    email: '',
    celular: '',
    perfil: 'orgao_responsavel',
    orgao_instituicao: 'Defesa Civil de Maceió'
  };

  constructor(private http: HttpClient) {}

  ngOnInit(): void {
    this.carregarUsuarios();
  }

  carregarUsuarios(): void {
    this.http.get<any>('/api/usuarios/').subscribe({
      next: (dados) => {
        this.usuarios = Array.isArray(dados) ? dados : (dados.results || []);
      },
      error: () => {}
    });
  }

  alternarSituacao(usuario: Usuario): void {
    this.http.post<Usuario>(`/api/usuarios/${usuario.id}/alternar-situacao/`, {}).subscribe({
      next: (atualizado) => {
        usuario.situacao = atualizado.situacao;
      },
      error: () => {}
    });
  }

  cadastrarUsuario(): void {
    this.mensagemSucesso = '';
    this.mensagemErro = '';

    this.http.post<Usuario>('/api/usuarios/', this.novoUsuario).subscribe({
      next: (criado) => {
        this.usuarios.push(criado);
        this.exibirFormulario = false;
        this.mensagemSucesso = 'Usuário cadastrado com sucesso!';
      },
      error: (erro) => {
        this.mensagemErro = erro?.error?.mensagem || 'Erro ao cadastrar usuário.';
      }
    });
  }
}
