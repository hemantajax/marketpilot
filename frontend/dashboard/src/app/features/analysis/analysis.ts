import { DatePipe, DecimalPipe } from '@angular/common';
import { HttpErrorResponse, httpResource } from '@angular/common/http';
import { Component, computed, input } from '@angular/core';
import { RouterLink } from '@angular/router';

interface AnalysisResponse {
  currency: string;
  as_of: string;
  indicators: {
    ema_20: number | null;
    ema_50: number | null;
    ema_200: number | null;
    rsi_14: number | null;
    macd: number | null;
    macd_signal: number | null;
    macd_histogram: number | null;
    atr_14: number | null;
    relative_volume_20: number | null;
  };
}

const INDICATOR_LABELS = {
  ema_20: 'EMA 20',
  ema_50: 'EMA 50',
  ema_200: 'EMA 200',
  rsi_14: 'RSI 14',
  macd: 'MACD',
  macd_signal: 'MACD signal',
  macd_histogram: 'MACD histogram',
  atr_14: 'ATR 14',
  relative_volume_20: 'Relative volume (20 bars)',
} satisfies Record<keyof AnalysisResponse['indicators'], string>;

@Component({
  selector: 'app-analysis',
  imports: [DatePipe, DecimalPipe, RouterLink],
  templateUrl: './analysis.html',
})
export class Analysis {
  readonly exchange = input.required<string>();
  readonly symbol = input.required<string>();

  protected readonly analysis = httpResource<AnalysisResponse>(
    () => `/api/market/indicators/${encodeURIComponent(this.exchange())}/${encodeURIComponent(this.symbol())}`,
  );
  protected readonly unavailable = computed(() => {
    const error = this.analysis.error();
    return error instanceof HttpErrorResponse && error.status === 404;
  });
  protected readonly rows = computed(() => {
    if (!this.analysis.hasValue()) return [];
    const values = this.analysis.value().indicators;
    return (Object.keys(INDICATOR_LABELS) as (keyof typeof INDICATOR_LABELS)[]).map((key) => ({
      label: INDICATOR_LABELS[key],
      value: values[key],
    }));
  });
}
