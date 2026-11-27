import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { AreaRisco } from '../modelos/area_risco.modelo';

@Injectable({
  providedIn: 'root'
})
export class ServicoAreaRisco {
  private readonly urlBase = '/api/areas-risco';

  constructor(private http: HttpClient) {}

  listarTodas(): Observable<AreaRisco[]> {
    return this.http.get<AreaRisco[]>(`${this.urlBase}/`);
  }

  obterPorId(id: number): Observable<AreaRisco> {
    return this.http.get<AreaRisco>(`${this.urlBase}/${id}/`);
  }

  cadastrar(dados: Partial<AreaRisco>): Observable<AreaRisco> {
    return this.http.post<AreaRisco>(`${this.urlBase}/`, dados);
  }

  atualizar(id: number, dados: Partial<AreaRisco>): Observable<AreaRisco> {
    return this.http.put<AreaRisco>(`${this.urlBase}/${id}/`, dados);
  }

  alternarSituacao(id: number): Observable<AreaRisco> {
    return this.http.post<AreaRisco>(`${this.urlBase}/${id}/alternar-situacao/`, {});
  }
}
