import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Morador, MoradorTabelaConsulta } from '../modelos/morador.modelo';

@Injectable({
  providedIn: 'root'
})
export class ServicoMorador {
  private readonly urlBase = '/api/moradores';

  constructor(private http: HttpClient) {}

  obterMeuCadastro(): Observable<Morador> {
    return this.http.get<Morador>(`${this.urlBase}/me/`);
  }

  atualizarMeuCadastro(dados: Partial<Morador>): Observable<Morador> {
    return this.http.put<Morador>(`${this.urlBase}/me/`, dados);
  }

  consultarMoradoresEmergencia(areaRiscoId?: number | string): Observable<MoradorTabelaConsulta[]> {
    let params = new HttpParams();
    if (areaRiscoId !== undefined && areaRiscoId !== null && areaRiscoId !== '-1') {
      params = params.set('area_id', areaRiscoId.toString());
    }
    return this.http.get<MoradorTabelaConsulta[]>(`${this.urlBase}/consulta-emergencia/`, { params });
  }

  cadastrarMorador(dados: Partial<Morador>): Observable<Morador> {
    return this.http.post<Morador>(`${this.urlBase}/`, dados);
  }

  listarHistorico(moradorId: number): Observable<any[]> {
    return this.http.get<any[]>(`${this.urlBase}/${moradorId}/historico/`);
  }
}
