import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { AcaoPublica } from '../modelos/acao.modelo';

@Injectable({
  providedIn: 'root'
})
export class ServicoAcao {
  private readonly urlBase = '/api/acoes';

  constructor(private http: HttpClient) { }

  listarTodas(): Observable<AcaoPublica[]> {
    return this.http.get<AcaoPublica[]>(`${this.urlBase}/`);
  }

  publicar(dados: Partial<AcaoPublica>): Observable<AcaoPublica> {
    return this.http.post<AcaoPublica>(`${this.urlBase}/`, dados);
  }

  excluir(id: number): Observable<void> {
    return this.http.delete<void>(`${this.urlBase}/${id}/`);
  }
}
