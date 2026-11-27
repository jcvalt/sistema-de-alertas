import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { OrientacaoPrevencao } from '../modelos/prevencao.modelo';

@Injectable({
  providedIn: 'root'
})
export class ServicoPrevencao {
  private readonly urlBase = '/api/prevencao';

  constructor(private http: HttpClient) {}

  listarTodas(): Observable<OrientacaoPrevencao[]> {
    return this.http.get<OrientacaoPrevencao[]>(`${this.urlBase}/`);
  }

  publicar(dados: Partial<OrientacaoPrevencao>): Observable<OrientacaoPrevencao> {
    return this.http.post<OrientacaoPrevencao>(`${this.urlBase}/`, dados);
  }

  excluir(id: number): Observable<void> {
    return this.http.delete<void>(`${this.urlBase}/${id}/`);
  }
}
