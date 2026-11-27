import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, tap } from 'rxjs';
import { Ocorrencia, SituacaoOcorrencia } from '../modelos/ocorrencia.modelo';
import { ServicoArmazenamentoLocal } from './armazenamento_local.service';

@Injectable({
  providedIn: 'root'
})
export class ServicoOcorrencia {
  private readonly urlBase = '/api/ocorrencias';
  private readonly CHAVE_FILA_OFFLINE = 'fila_ocorrencias_offline';

  constructor(
    private http: HttpClient,
    private armazenamento: ServicoArmazenamentoLocal
  ) {}

  notificarOcorrencia(formData: FormData): Observable<Ocorrencia> {
    return this.http.post<Ocorrencia>(`${this.urlBase}/notificar/`, formData);
  }

  obterMinhasOcorrencias(): Observable<Ocorrencia[]> {
    return this.http.get<Ocorrencia[]>(`${this.urlBase}/minhas/`);
  }

  listarTodas(): Observable<Ocorrencia[]> {
    return this.http.get<Ocorrencia[]>(`${this.urlBase}/`);
  }

  alterarSituacao(ocorrenciaId: number, situacao: SituacaoOcorrencia, parecer?: string): Observable<Ocorrencia> {
    return this.http.patch<Ocorrencia>(`${this.urlBase}/${ocorrenciaId}/situacao/`, {
      situacao,
      parecer_orgao: parecer || ''
    });
  }

  // RNF05: Enfileiramento offline e sincronização
  enfileirarOcorrenciaOffline(dados: any): void {
    const fila = this.armazenamento.obterItem<any[]>(this.CHAVE_FILA_OFFLINE) || [];
    fila.push(dados);
    this.armazenamento.salvarItem(this.CHAVE_FILA_OFFLINE, fila);
  }

  obterFilaOffline(): any[] {
    return this.armazenamento.obterItem<any[]>(this.CHAVE_FILA_OFFLINE) || [];
  }

  limparFilaOffline(): void {
    this.armazenamento.removerItem(this.CHAVE_FILA_OFFLINE);
  }
}
