import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CurrencyPipe } from '@angular/common';
import { ConsumoService, Consumo, Lectura } from './consumo.service';

@Component({
  selector: 'app-root',
  imports: [FormsModule, CurrencyPipe],
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App {
  private api = inject(ConsumoService);

  lectura: Lectura = {
    servicio: 'energia',
    periodo: new Date().toISOString().slice(0, 7),
    lectura_anterior: 0,
    lectura_actual: 0,
  };

  resultado = signal<Consumo | null>(null);
  historial = signal<Consumo[]>([]);
  error = signal('');

  constructor() {
    this.cargarHistorial();
  }

  cargarHistorial() {
    this.api.listar().subscribe((datos) => this.historial.set(datos));
  }

  calcular() {
    this.error.set('');
    this.api.registrar(this.lectura).subscribe({
      next: (r) => {
        this.resultado.set(r);
        this.cargarHistorial();
      },
      error: (e) => {
        const detalle = e.error?.detail;
        this.error.set(
          e.status === 0 ? 'Sin conexión con el backend'
          : typeof detalle === 'string' ? detalle
          : 'Revise los datos ingresados'
        );
      },
    });
  }
}
