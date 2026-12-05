import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';

export interface Lectura {
  servicio: 'energia' | 'agua';
  periodo: string; // AAAA-MM
  lectura_anterior: number;
  lectura_actual: number;
}

export interface Consumo extends Lectura {
  id?: number;
  unidad: string;
  consumo: number;
  total: number;
}

@Injectable({ providedIn: 'root' })
export class ConsumoService {
  private http = inject(HttpClient);
  private url = 'http://localhost:8000/api/consumos';

  listar() {
    return this.http.get<Consumo[]>(this.url);
  }

  registrar(lectura: Lectura) {
    return this.http.post<Consumo>(this.url, lectura);
  }
}
