import { CurrencyPipe } from '@angular/common';
import { Component, computed, signal } from '@angular/core';
import { FormField, form, max, min, validate } from '@angular/forms/signals';

const INSTRUMENTS = {
  AAPL: { currency: 'USD', limit: 2500, price: 205.42 },
  INFY: { currency: 'INR', limit: 20000, price: 1542.85 },
} as const;

interface Draft {
  symbol: keyof typeof INSTRUMENTS;
  quantity: number;
}

interface Preview extends Draft {
  currency: string;
  unitPrice: number;
  total: number;
  limit: number;
}

interface Decision {
  id: number;
  preview: Preview;
  status: 'Approved' | 'Rejected';
}

@Component({
  selector: 'app-paper-trading',
  imports: [CurrencyPipe, FormField],
  templateUrl: './paper-trading.html',
})
export class PaperTrading {
  private readonly draft = signal<Draft>({ symbol: 'AAPL', quantity: 1 });
  protected readonly orderForm = form(this.draft, (path) => {
    min(path.quantity, 1);
    max(path.quantity, 100);
    validate(path.quantity, ({ value }) => Number.isInteger(value())
      ? undefined
      : { kind: 'wholeShares' });
  });
  protected readonly preview = computed<Preview | undefined>(() => {
    if (this.orderForm().invalid()) return undefined;
    const { symbol, quantity } = this.draft();
    const { currency, price, limit } = INSTRUMENTS[symbol];
    return { symbol, quantity, currency, unitPrice: price, total: quantity * price, limit };
  });
  protected readonly pending = signal<Preview | undefined>(undefined);
  protected readonly decisions = signal<Decision[]>([]);
  protected readonly canReview = computed(() => {
    const preview = this.preview();
    return !!preview && preview.total <= preview.limit && !this.pending();
  });

  protected requestReview(): void {
    const preview = this.preview();
    if (preview && this.canReview()) {
      this.pending.set(preview);
    }
  }

  protected decide(status: Decision['status']): void {
    const preview = this.pending();
    if (!preview) return;
    this.decisions.update((decisions) => [{ id: decisions.length + 1, preview, status }, ...decisions]);
    this.pending.set(undefined);
  }
}
