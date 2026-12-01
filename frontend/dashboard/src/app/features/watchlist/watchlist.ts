import { CurrencyPipe, DatePipe, DecimalPipe } from '@angular/common';
import { Component, DestroyRef, inject, signal } from '@angular/core';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';

import { FormField, form, pattern, required, submit } from '@angular/forms/signals';
import { RouterLink } from '@angular/router';
import { firstValueFrom, type Observable } from 'rxjs';

import { WatchlistApi, type Instrument, type WatchlistResponse } from './watchlist-api';

type WatchlistState =
  | { status: 'loading' }
  | { status: 'error' }
  | { status: 'ready'; watchlist: WatchlistResponse };

@Component({
  selector: 'app-watchlist',
  imports: [CurrencyPipe, DatePipe, DecimalPipe, FormField, RouterLink],
  templateUrl: './watchlist.html',
})
export class Watchlist {
  private readonly api = inject(WatchlistApi);
  private readonly destroyRef = inject(DestroyRef);
  protected readonly state = signal<WatchlistState>({ status: 'loading' });

  protected readonly saving = signal(false);
  protected readonly saveError = signal('');
  private readonly draft = signal<Instrument>({ exchange: 'NASDAQ', symbol: '' });
  protected readonly instrumentForm = form(this.draft, (path) => {
    required(path.symbol, { message: 'Enter a stock symbol.' });
    pattern(path.symbol, /^[A-Za-z0-9][A-Za-z0-9.&-]{0,19}$/, {
      message: 'Enter up to 20 letters, numbers, dots, ampersands, or hyphens.',
    });
  });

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

  protected add(): void {
    if (this.saving()) return;
    void submit(this.instrumentForm, async () => {
      if (await this.save(this.api.addInstrument(this.draft()))) {
        this.instrumentForm().reset({ ...this.draft(), symbol: '' });
      }
    });
  }

  protected remove(instrument: Instrument): void {
    if (this.saving()) return;
    void this.save(this.api.removeInstrument(instrument));
  }

  private async save(request: Observable<WatchlistResponse>): Promise<boolean> {
    this.saving.set(true);
    this.saveError.set('');
    try {
      const watchlist = await firstValueFrom(request.pipe(takeUntilDestroyed(this.destroyRef)));
      this.state.set({ status: 'ready', watchlist });
      return true;
    } catch {
      this.saveError.set('Couldn’t update the watchlist. Try again.');
      return false;
    } finally {
      this.saving.set(false);
    }
  }
}
