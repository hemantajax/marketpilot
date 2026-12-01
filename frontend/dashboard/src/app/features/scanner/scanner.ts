import { httpResource } from '@angular/common/http';
import { Component, computed, signal } from '@angular/core';
import { RouterLink } from '@angular/router';

const SIGNAL_LABELS = {
  BUY_CANDIDATE: 'Buy candidate',
  WATCH: 'Watch',
  NO_TRADE: 'No trade',
} as const;

type Signal = keyof typeof SIGNAL_LABELS;

interface Candidate {
  symbol: string;
  exchange: 'NASDAQ' | 'NSE';
  signal: Signal;
  reason: string;
}

interface ScanResults {
  source: 'sample';
  candidates: Candidate[];
}

@Component({
  selector: 'app-scanner',
  imports: [RouterLink],
  templateUrl: './scanner.html',
})
export class Scanner {
  protected readonly scan = httpResource<ScanResults>(() => '/api/scanner');
  protected readonly labels = SIGNAL_LABELS;
  protected readonly filters = ['All', 'BUY_CANDIDATE', 'WATCH', 'NO_TRADE'] as const;
  protected readonly filter = signal<Signal | 'All'>('All');
  protected readonly candidates = computed(() => {
    if (!this.scan.hasValue()) return [];
    const selected = this.filter();
    const results = this.scan.value().candidates;
    return selected === 'All' ? results : results.filter((candidate) => candidate.signal === selected);
  });
}
