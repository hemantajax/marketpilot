import { HttpClient } from '@angular/common/http';
import { inject, Service } from '@angular/core';

interface SampleQuote {
  symbol: string;
  exchange: 'NASDAQ' | 'NSE';
  currency: 'USD' | 'INR';
  price: number;
  daily_change_percent: number;
}

export interface WatchlistResponse {
  source: 'sample';
  quotes: SampleQuote[];
}

@Service()
export class WatchlistApi {
  private readonly http = inject(HttpClient);

  getWatchlist() {
    return this.http.get<WatchlistResponse>('/api/watchlists');
  }
}
