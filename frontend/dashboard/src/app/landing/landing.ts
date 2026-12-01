import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';

@Component({
  selector: 'app-landing',
  imports: [RouterLink],
  template: `
    <section class="landing-panel">
      <h1>MarketPilot</h1>
      <p class="text-body-secondary mb-4">Track your watchlist and review sample trading signals.</p>
      <div class="d-flex flex-wrap gap-2">
        <a class="btn btn-primary" routerLink="/watchlist">Open watchlist</a>
        <a class="btn btn-outline-primary" routerLink="/scanner">View scanner</a>
      </div>
    </section>
  `,
  styles: `
    .landing-panel {
      background: #fff;
      border: 1px solid var(--bs-border-color);
      border-radius: 1.25rem;
      padding: clamp(1.5rem, 5vw, 4rem);
    }

    h1 {
      font-size: clamp(2rem, 5vw, 3.25rem);
      margin-bottom: 0.75rem;
    }
  `,
})
export class Landing {}
