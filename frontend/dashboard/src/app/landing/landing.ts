import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';

@Component({
  selector: 'app-landing',
  imports: [RouterLink],
  template: `
    <h1 class="h3">MarketPilot</h1>
    <p>Review stock quotes on your watchlist.</p>
    <a class="btn btn-primary" routerLink="/watchlist">Open watchlist</a>
  `,
})
export class Landing {}
