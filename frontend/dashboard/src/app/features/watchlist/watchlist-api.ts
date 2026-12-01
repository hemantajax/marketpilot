import { HttpClient } from '@angular/common/http';
import { inject, Service } from '@angular/core';

export interface Instrument {
  symbol: string;
  exchange: 'NASDAQ' | 'NSE';
}

interface SampleQuote extends Instrument {
  currency: 'USD' | 'INR';
  price: number | null;
  daily_change_percent: number | null;
  quoted_at: string | null;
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

  addInstrument(instrument: Instrument) {
    return this.http.post<WatchlistResponse>('/api/watchlists', instrument);
  }

  removeInstrument({ exchange, symbol }: Instrument) {
    return this.http.delete<WatchlistResponse>(
      `/api/watchlists/${exchange}/${encodeURIComponent(symbol)}`,
    );
  }
}
