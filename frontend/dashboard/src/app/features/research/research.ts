import { Component, computed, signal } from '@angular/core';
import { RouterLink } from '@angular/router';

@Component({
  selector: 'app-research',
  imports: [RouterLink],
  templateUrl: './research.html',
})
export class Research {
  protected readonly instruments = [
    { symbol: 'AAPL', exchange: 'NASDAQ' },
    { symbol: 'INFY', exchange: 'NSE' },
  ] as const;
  protected readonly selected = signal<(typeof this.instruments)[number]>(this.instruments[0]);
  protected readonly packet = computed(() => {
    const { symbol, exchange } = this.selected();
    return [
      `# Research request for ${symbol} (${exchange})`,
      '',
      'Identify recent company developments, upcoming events, and material risks.',
      'Cite dated primary sources and distinguish confirmed facts from assumptions.',
      'Treat MarketPilot sample market data as synthetic.',
    ].join('\n');
  });
  protected readonly downloadUrl = computed(
    () => `data:text/markdown;charset=utf-8,${encodeURIComponent(this.packet())}`,
  );
}
