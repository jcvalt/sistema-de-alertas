import { Component, OnInit, OnDestroy } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Router } from '@angular/router';
import { Subscription, interval } from 'rxjs';
import { ServicoAlerta } from '../../../nucleo/servicos/alerta.service';
import { ServicoAutenticacao } from '../../../nucleo/servicos/autenticacao.service';
import { ServicoAcao } from '../../../nucleo/servicos/acao.service';
import { Alerta } from '../../../nucleo/modelos/alerta.modelo';

@Component({
  selector: 'app-inicio-morador',
  standalone: true,
  imports: [CommonModule],
  template: `
    <h2>Olá, {{ primeiroNome }} 👋</h2>

    <!-- Card de Alerta Ativo ou Sem Alerta -->
    <div *ngIf="alertaAtivo; else semAlerta" class="card al">
      <h3>⚠️ {{ alertaAtivo.nivel }} – {{ alertaAtivo.area_nome || areaMorador }}</h3>
      <p style="margin:4px 0">
        <span class="tag r">Gravidade: {{ alertaAtivo.gravidade }}</span>
        <span class="tag">{{ alertaAtivo.hora_formatada }}</span>
      </p>
      <p style="margin:6px 0 0">{{ alertaAtivo.descricao_orientacoes }}</p>
    </div>

    <ng-template #semAlerta>
      <div class="card okc">
        <h3>✅ Sem alertas ativos</h3>
        <span class="sm">Você mora na {{ areaMorador }}. Avisaremos aqui e por notificação.</span>
      </div>
    </ng-template>

    <!-- Card Notificar Ocorrência -->
    <div class="card">
      <h3>Ver algo estranho?</h3>
      <span class="sm">Rachaduras, solo cedendo, água barrenta…</span>
      <button class="btn" (click)="router.navigate(['/morador/ocorrencia'])">
        Notificar ocorrência
      </button>
    </div>

    <!-- Card Últimas Ações do Órgão Público -->
    <div class="card">
      <h3>Últimas ações do órgão público</h3>
      <span class="sm">{{ resumoUltimaAcao }}</span>
      <br>
      <button class="btn s" style="margin-top:8px" (click)="router.navigate(['/morador/acoes'])">
        Ver ações
      </button>
    </div>
  `,
  styles: []
})
export class ComponenteInicioMorador implements OnInit, OnDestroy {
  alertaAtivo: Alerta | null = null;
  areaMorador: string = 'Encosta do Pinheiro';
  resumoUltimaAcao: string = 'Obra de contenção na Encosta do Pinheiro – em andamento';
  private inscricaoPolling?: Subscription;

  constructor(
    public router: Router,
    private servicoAlerta: ServicoAlerta,
    private servicoAuth: ServicoAutenticacao,
    private servicoAcao: ServicoAcao
  ) {}

  get primeiroNome(): string {
    const nomeCompleto = this.servicoAuth.usuarioLogado?.nome_completo || 'Maria da Silva';
    return nomeCompleto.split(' ')[0];
  }

  ngOnInit(): void {
    this.carregarAlerta();
    this.carregarUltimaAcao();

    // RNF03: Polling curto a cada 10 segundos para entrega garantida em menos de 60s
    this.inscricaoPolling = interval(10000).subscribe(() => {
      this.carregarAlerta();
    });
  }

  ngOnDestroy(): void {
    this.inscricaoPolling?.unsubscribe();
  }

  carregarAlerta(): void {
    this.servicoAlerta.obterAlertaAtivo().subscribe({
      next: (resposta) => {
        if (resposta.area_morador) {
          this.areaMorador = resposta.area_morador;
        }
        this.alertaAtivo = resposta.ativo ? resposta.alerta : null;
      },
      error: () => {
        // RNF05: Em caso de falha de rede/offline, exibe último alerta em cache
        const cache = this.servicoAlerta.obterUltimoAlertaCacheOffline();
        if (cache && cache.situacao === 'Ativo') {
          this.alertaAtivo = cache;
        }
      }
    });
  }

  carregarUltimaAcao(): void {
    this.servicoAcao.listarTodas().subscribe({
      next: (acoes) => {
        if (acoes && acoes.length > 0) {
          const a = acoes[0];
          this.resumoUltimaAcao = `${a.titulo} – ${a.tipo.toLowerCase()}`;
        }
      },
      error: () => {}
    });
  }
}
