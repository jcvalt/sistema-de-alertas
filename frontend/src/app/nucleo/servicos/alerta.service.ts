import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, tap } from 'rxjs';
import { Alerta, RespostaAlertaAtivo } from '../modelos/alerta.modelo';
import { ServicoArmazenamentoLocal } from './armazenamento_local.service';

@Injectable({
  providedIn: 'root'
})
export class ServicoAlerta {
  private readonly urlBase = '/api/alertas';
  private readonly CHAVE_CACHE_ALERTA = 'ultimo_alerta_recebido_cache';

  constructor(
    private http: HttpClient,
    private armazenamento: ServicoArmazenamentoLocal
  ) {}

  emitirAlerta(dados: Partial<Alerta>): Observable<{ sucesso: boolean; mensagem: string; total_entregues: number; alerta: Alerta }> {
    return this.http.post<{ sucesso: boolean; mensagem: string; total_entregues: number; alerta: Alerta }>(
      `${this.urlBase}/emitir/`,
      dados
    );
  }

  encerrarAlerta(alertaId: number): Observable<Alerta> {
    return this.http.post<Alerta>(`${this.urlBase}/${alertaId}/encerrar/`, {});
  }

  obterAlertaAtivo(): Observable<RespostaAlertaAtivo> {
    return this.http.get<RespostaAlertaAtivo>(`${this.urlBase}/ativo/`).pipe(
      tap(resposta => {
        // RNF05: Salva em cache local para visualização em modo offline/sem rede
        if (resposta.ativo && resposta.alerta) {
          this.armazenamento.salvarItem(this.CHAVE_CACHE_ALERTA, resposta.alerta);
        }
      })
    );
  }

  obterUltimoAlertaCacheOffline(): Alerta | null {
    return this.armazenamento.obterItem<Alerta>(this.CHAVE_CACHE_ALERTA);
  }

  listarHistorico(): Observable<Alerta[]> {
    return this.http.get<Alerta[]>(`${this.urlBase}/historico/`);
  }
}
