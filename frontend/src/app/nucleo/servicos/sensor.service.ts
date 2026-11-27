import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { SensorMonitoramento, AvisoSensor } from '../modelos/sensor.modelo';

@Injectable({
  providedIn: 'root'
})
export class ServicoSensor {
  private readonly urlBase = '/api/sensores';

  constructor(private http: HttpClient) {}

  listarTodos(): Observable<SensorMonitoramento[]> {
    return this.http.get<SensorMonitoramento[]>(`${this.urlBase}/`);
  }

  cadastrar(dados: Partial<SensorMonitoramento>): Observable<SensorMonitoramento> {
    return this.http.post<SensorMonitoramento>(`${this.urlBase}/`, dados);
  }

  listarAvisos(): Observable<AvisoSensor[]> {
    return this.http.get<AvisoSensor[]>(`${this.urlBase}/avisos/`);
  }

  avaliarAviso(avisoId: number, situacao: 'Avaliado' | 'Descartado'): Observable<AvisoSensor> {
    return this.http.patch<AvisoSensor>(`${this.urlBase}/avisos/${avisoId}/avaliar/`, { situacao });
  }

  enviarLeitura(identificacaoSensor: string, valorLido: number): Observable<any> {
    return this.http.post<any>(`${this.urlBase}/leituras/`, {
      identificacao_sensor: identificacaoSensor,
      valor_lido: valorLido
    });
  }
}
