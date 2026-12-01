import { CurrencyPipe, DecimalPipe } from '@angular/common';
import { Component, DestroyRef, inject, signal } from '@angular/core';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';

import { WatchlistApi, type WatchlistResponse } from './watchlist-api';

type WatchlistState =
  | { status: 'loading' }
  | { status: 'error' }
  | { status: 'ready'; watchlist: WatchlistResponse };

@Component({
  selector: 'app-watchlist',
  imports: [CurrencyPipe, DecimalPipe],
  templateUrl: './watchlist.html',
})
export class Watchlist {
  private readonly api = inject(WatchlistApi);
  private readonly destroyRef = inject(DestroyRef);
  protected readonly state = signal<WatchlistState>({ status: 'loading' });

  constructor() {
    this.load();
  }

  protected load(): void {
    this.state.set({ status: 'loading' });
    this.api.getWatchlist().pipe(takeUntilDestroyed(this.destroyRef)).subscribe({
      next: (watchlist) => this.state.set({ status: 'ready', watchlist }),
      error: () => this.state.set({ status: 'error' }),
    });
  }
}
