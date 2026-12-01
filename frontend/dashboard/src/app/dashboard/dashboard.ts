import { CurrencyPipe, DecimalPipe } from '@angular/common';
import { HttpClient } from '@angular/common/http';
import { Component, inject, signal } from '@angular/core';
import { forkJoin } from 'rxjs';

interface SampleQuote {
  symbol: string;
  exchange: 'NASDAQ' | 'NSE';
  currency: 'USD' | 'INR';
  price: number;
  daily_change_percent: number;
}

interface Watchlist {
  source: 'sample';
  quotes: SampleQuote[];
}

type DashboardState =
  | { status: 'loading' }
  | { status: 'error' }
  | { status: 'ready'; watchlist: Watchlist };

@Component({
  selector: 'app-root',
  imports: [CurrencyPipe, DecimalPipe],
  templateUrl: './dashboard.html',
})
export class Dashboard {
  private readonly http = inject(HttpClient);
  protected readonly state = signal<DashboardState>({ status: 'loading' });

  constructor() {
    this.load();
  }

  protected load(): void {
    this.state.set({ status: 'loading' });
    forkJoin({
      health: this.http.get<{ status: 'ok' }>('/api/health'),
      watchlist: this.http.get<Watchlist>('/api/watchlists'),
    }).subscribe({
      next: ({ watchlist }) => this.state.set({ status: 'ready', watchlist }),
      error: () => this.state.set({ status: 'error' }),
    });
  }
}
