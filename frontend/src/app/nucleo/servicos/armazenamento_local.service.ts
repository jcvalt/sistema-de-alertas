import { Injectable } from '@angular/core';

@Injectable({
  providedIn: 'root'
})
export class ServicoArmazenamentoLocal {
  obterItem<T>(chave: string): T | null {
    try {
      const item = localStorage.getItem(chave);
      return item ? JSON.parse(item) : null;
    } catch {
      return null;
    }
  }

  salvarItem<T>(chave: string, valor: T): void {
    try {
      localStorage.setItem(chave, JSON.stringify(valor));
    } catch {
      // Ignora falhas de quota de storage local
    }
  }

  removerItem(chave: string): void {
    try {
      localStorage.removeItem(chave);
    } catch {
      // Ignora
    }
  }

  limpar(): void {
    try {
      localStorage.clear();
    } catch {
      // Ignora
    }
  }
}
