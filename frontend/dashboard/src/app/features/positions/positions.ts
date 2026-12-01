import { CurrencyPipe } from '@angular/common';
import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';

@Component({
  selector: 'app-positions',
  imports: [CurrencyPipe, RouterLink],
  templateUrl: './positions.html',
})
export class Positions {
  protected readonly positions = [
    { symbol: 'AAPL', exchange: 'NASDAQ', currency: 'USD', price: 205.42, stop: 198.20,
      status: 'Hold', reason: 'The sample price remains above the trailing stop.' },
    { symbol: 'INFY', exchange: 'NSE', currency: 'INR', price: 1542.85, stop: 1550,
      status: 'Review exit', reason: 'The sample price is below the trailing stop.' },
  ];
}
